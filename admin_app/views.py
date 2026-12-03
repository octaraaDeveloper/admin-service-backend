import json
from datetime import timedelta
from typing import Any

import jwt
from django.conf import settings
from django.db import connection
from django.http import JsonResponse
from django.utils import timezone
from django.views.decorators.csrf import csrf_exempt

from .models import AdminOTP, AdminTable


def _json_body(request):
    if request.method in {'GET', 'DELETE'}:
        return {}

    content_type = request.content_type or ''
    if 'application/json' in content_type:
        try:
            return json.loads(request.body.decode('utf-8') or '{}')
        except json.JSONDecodeError:
            return {}

    if request.POST:
        return request.POST.dict()

    return {}


def _issue_jwt(admin: AdminTable) -> str:
    secret = getattr(settings, 'JWT_SECRET_KEY', None) or 'octaraa-dev-secret-key'
    payload = {
        'admin_id': admin.id,
        'octaraa_id': admin.octaraa_id,
        'email_id': admin.email_id,
        'exp': timezone.now() + timedelta(days=1),
    }
    return jwt.encode(payload, secret, algorithm='HS256')


def _error(message: str, status: int = 400):
    return JsonResponse({'success': False, 'message': message}, status=status)


@csrf_exempt
def ping(request):
    try:
        with connection.cursor() as cursor:
            cursor.execute('SELECT 1')
        db = {'connected': True}
    except Exception as exc:
        db = {'connected': False, 'error': exc.__class__.__name__}

    status = 200 if db['connected'] else 503
    return JsonResponse({'app': 'live', 'database': db}, status=status)


@csrf_exempt
def create_admin(request):
    if request.method != 'POST':
        return _error('Method not allowed.', 405)

    payload = _json_body(request)
    full_name = str(payload.get('full_name') or '').strip()
    email_id = str(payload.get('email_id') or '').strip()
    mobile_number = str(payload.get('mobile_number') or '').strip()
    password = payload.get('password') or ''

    if not all([full_name, email_id, mobile_number, password]):
        return _error('full_name, email_id, mobile_number, and password are required.', 400)

    if AdminTable.objects.filter(email_id__iexact=email_id).exists():
        return _error('Admin with this email already exists.', 409)

    admin = AdminTable(
        full_name=full_name,
        email_id=email_id,
        mobile_number=mobile_number,
        added_by='SYSTEM',
    )
    admin.set_password(password)
    admin.save()

    return JsonResponse(
        {
            'success': True,
            'message': 'Admin created successfully.',
            'admin': {
                'id': admin.id,
                'octaraa_id': admin.octaraa_id,
                'email_id': admin.email_id,
                'mobile_number': admin.mobile_number,
                'full_name': admin.full_name,
                'added_by': admin.added_by,
            },
        },
        status=201,
    )


@csrf_exempt
def login_admin(request):
    if request.method != 'POST':
        return _error('Method not allowed.', 405)

    payload = _json_body(request)
    email_id = str(payload.get('email_id') or '').strip()
    password = payload.get('password') or ''

    if not email_id or not password:
        return _error('email_id and password are required.', 400)

    admin = AdminTable.objects.filter(email_id__iexact=email_id).first()
    if not admin or not admin.verify_password(password):
        return _error('Invalid email or password.', 401)

    token = _issue_jwt(admin)
    return JsonResponse({
        'success': True,
        'message': 'Login successful.',
        'token': token,
        'admin': {
            'id': admin.id,
            'octaraa_id': admin.octaraa_id,
            'email_id': admin.email_id,
            'full_name': admin.full_name,
        },
    })


@csrf_exempt
def forgot_password(request):
    if request.method != 'POST':
        return _error('Method not allowed.', 405)

    payload = _json_body(request)
    email_id = str(payload.get('email_id') or '').strip()

    if not email_id:
        return _error('email_id is required.', 400)

    otp_record = AdminOTP.objects.create(email_id=email_id, otp='111111', is_verified=False, is_used=False)
    return JsonResponse({
        'success': True,
        'message': 'OTP created successfully.',
        'otp_id': otp_record.id,
        'email_id': otp_record.email_id,
    })


@csrf_exempt
def verify_otp(request):
    if request.method != 'POST':
        return _error('Method not allowed.', 405)

    payload = _json_body(request)
    otp_id = payload.get('otp_id')
    otp = str(payload.get('otp') or '').strip()

    if otp_id is None or not otp:
        return _error('otp_id and otp are required.', 400)

    try:
        otp_record = AdminOTP.objects.get(pk=otp_id)
    except AdminOTP.DoesNotExist:
        return _error('Invalid otp_id.', 404)

    if otp_record.is_used:
        return _error('This OTP has already been used.', 400)

    if otp_record.otp != otp:
        return _error('Invalid OTP.', 400)

    otp_record.is_verified = True
    otp_record.save(update_fields=['is_verified', 'updated_at'])

    return JsonResponse({
        'success': True,
        'message': 'OTP verified successfully.',
        'otp_id': otp_record.id,
        'email_id': otp_record.email_id,
    })


@csrf_exempt
def reset_password(request):
    if request.method != 'POST':
        return _error('Method not allowed.', 405)

    payload = _json_body(request)
    otp_id = payload.get('otp_id')
    password = payload.get('password') or ''

    if otp_id is None or not password:
        return _error('otp_id and password are required.', 400)

    try:
        otp_record = AdminOTP.objects.get(pk=otp_id)
    except AdminOTP.DoesNotExist:
        return _error('Invalid otp_id.', 404)

    if otp_record.is_used:
        return _error('This OTP has already been used and cannot be reused.', 400)

    if not otp_record.is_verified:
        return _error('OTP must be verified before resetting the password.', 400)

    admin = AdminTable.objects.filter(email_id__iexact=otp_record.email_id).first()
    if not admin:
        return _error('Admin account not found for this OTP.', 404)

    admin.set_password(password)
    admin.save()

    otp_record.is_used = True
    otp_record.used_at = timezone.now()
    otp_record.save(update_fields=['is_used', 'used_at', 'updated_at'])

    token = _issue_jwt(admin)
    return JsonResponse({
        'success': True,
        'message': 'Password reset successful.',
        'token': token,
        'admin': {
            'id': admin.id,
            'octaraa_id': admin.octaraa_id,
            'email_id': admin.email_id,
            'full_name': admin.full_name,
        },
    })

def getDashboardOverall(request):
    if request.method != 'GET':
        return _error('Method not allowed.', 405)
    # the dashboard data API call request will also have a parameter value which has the filter for the dashboard.
    # the possible values for filter will be 'Month', 'Quarter', 'Half Year', 'Year', 'All'
    # you can retrieve this filter value from the request's query parameters if needed, e.g., request.GET.get('filter')
    filter_value = request.GET.get('filter', 'All')


    dashboard_data = {
        "mutual_funds":{
            'aum': 1000000.0,
            'monthly_sip': 30000.0,
            'imported_investments': 100000.0,
            'sip_investors': 12,
            'sip_count': 14,
            'equity_aum': 500000.0,
            'debt_aum': 300000.0,
            'other': 200000.0,
            'total_aum': 1000000.0,
        },
        "fixed_deposit": {
            'aum': 200000.0,
            'deposit_number': 4,
            'investor_count': 4
        }
    }

    return JsonResponse({
        'success': True,
        'message': 'Dashboard data retrieved successfully.',
        'data': dashboard_data,
    })

def getAumTrend(request):
    if request.method != 'GET':
        return _error('Method not allowed.', 405)

    filter_value = request.GET.get('filter', 'All')

    aum_trend_data = {
        "mutual_funds": [
            {'date': '2026-11-11', 'aum': 1000000.0},
            {'date': '2026-11-10', 'aum': 990000.0},
            {'date': '2026-11-09', 'aum': 980000.0},
            {'date': '2026-11-08', 'aum': 970000.0},
            {'date': '2026-11-07', 'aum': 960000.0},
            {'date': '2026-11-06', 'aum': 950000.0},
            {'date': '2026-11-05', 'aum': 940000.0},
            {'date': '2026-11-04', 'aum': 930000.0},
            {'date': '2026-11-03', 'aum': 920000.0},
            {'date': '2026-11-02', 'aum': 910000.0},
            {'date': '2026-11-01', 'aum': 900000.0},
            {'date': '2026-10-31', 'aum': 890000.0},
            {'date': '2026-10-30', 'aum': 880000.0},
            {'date': '2026-10-29', 'aum': 870000.0},
            {'date': '2026-10-28', 'aum': 860000.0},
            {'date': '2026-10-27', 'aum': 850000.0},
            {'date': '2026-10-26', 'aum': 840000.0},
            {'date': '2026-10-25', 'aum': 830000.0},
            {'date': '2026-10-24', 'aum': 820000.0},
            {'date': '2026-10-23', 'aum': 810000.0},
            {'date': '2026-10-22', 'aum': 800000.0},
            {'date': '2026-10-21', 'aum': 790000.0},
            {'date': '2026-10-20', 'aum': 780000.0},
            {'date': '2026-10-19', 'aum': 770000.0},
            {'date': '2026-10-18', 'aum': 760000.0},
            {'date': '2026-10-17', 'aum': 750000.0},
            {'date': '2026-10-16', 'aum': 740000.0},
            {'date': '2026-10-15', 'aum': 730000.0},
            {'date': '2026-10-14', 'aum': 720000.0}
        ],
        "fixed_deposit": [
            {'date': '2026-11-11', 'aum': 200000.0},
            {'date': '2026-11-10', 'aum': 195000.0},
            {'date': '2026-11-09', 'aum': 190000.0},
            {'date': '2026-11-08', 'aum': 185000.0},
            {'date': '2026-11-07', 'aum': 180000.0},
            {'date': '2026-11-06', 'aum': 175000.0},
            {'date': '2026-11-05', 'aum': 170000.0},
            {'date': '2026-11-04', 'aum': 165000.0},
            {'date': '2026-11-03', 'aum': 160000.0},
            {'date': '2026-11-02', 'aum': 155000.0},
            {'date': '2026-11-01', 'aum': 150000.0},
            {'date': '2026-10-31', 'aum': 145000.0},
            {'date': '2026-10-30', 'aum': 140000.0},
            {'date': '2026-10-29', 'aum': 135000.0},
            {'date': '2026-10-28', 'aum': 130000.0},
            {'date': '2026-10-27', 'aum': 125000.0},
            {'date': '2026-10-26', 'aum': 120000.0},
            {'date': '2026-10-25', 'aum': 115000.0},
            {'date': '2026-10-24', 'aum': 110000.0},
            {'date': '2026-10-23', 'aum': 105000.0},
            {'date': '2026-10-22', 'aum': 100000.0},
            {'date': '2026-10-21', 'aum': 95000.0},
            {'date': '2026-10-20', 'aum': 90000.0},
            {'date': '2026-10-19', 'aum': 85000.0},
            {'date': '2026-10-18', 'aum': 80000.0},
            {'date': '2026-10-17', 'aum': 75000.0},
            {'date': '2026-10-16', 'aum': 70000.0},
            {'date': '2026-10-15', 'aum': 65000.0},
            {'date': '2026-10-14', 'aum': 60000.0}
        ]
    }

    return JsonResponse({
        'success': True,
        'message': 'AUM trend data retrieved successfully.',
        'data': aum_trend_data,
    })