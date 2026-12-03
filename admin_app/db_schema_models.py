# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class AmcTable(models.Model):
    id = models.BigAutoField(primary_key=True)
    amc_name = models.CharField(max_length=256)
    logo_url = models.CharField(max_length=512)
    amc_website = models.CharField(max_length=512)
    is_active = models.BooleanField()
    created_at = models.DateField()
    updated_at = models.DateField()
    scheme_count = models.IntegerField()
    avg_3y = models.FloatField()
    avg_5y = models.FloatField()
    total_aum = models.FloatField()
    managers = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'amc_table'


class AuthGroup(models.Model):
    name = models.CharField(unique=True, max_length=150)

    class Meta:
        managed = False
        db_table = 'auth_group'


class AuthGroupPermissions(models.Model):
    id = models.BigAutoField(primary_key=True)
    group = models.ForeignKey(AuthGroup, models.DO_NOTHING)
    permission = models.ForeignKey('AuthPermission', models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_group_permissions'
        unique_together = (('group', 'permission'),)


class AuthPermission(models.Model):
    name = models.CharField(max_length=255)
    content_type = models.ForeignKey('DjangoContentType', models.DO_NOTHING)
    codename = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'auth_permission'
        unique_together = (('content_type', 'codename'),)


class BlogBlogcategory(models.Model):
    id = models.BigAutoField(primary_key=True)
    name = models.CharField(unique=True, max_length=120)
    slug = models.CharField(unique=True, max_length=140)
    is_active = models.BooleanField()
    created_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'blog_blogcategory'


class BlogBlogpost(models.Model):
    id = models.BigAutoField(primary_key=True)
    title = models.CharField(max_length=255)
    slug = models.CharField(unique=True, max_length=280)
    short_description = models.TextField()
    author = models.CharField(max_length=120)
    tags = models.CharField(max_length=255)
    featured_image = models.CharField(max_length=1024, blank=True, null=True)
    author_image = models.CharField(max_length=1024, blank=True, null=True)
    content = models.TextField()
    is_published = models.BooleanField()
    published_at = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    category = models.ForeignKey(BlogBlogcategory, models.DO_NOTHING)
    is_processed = models.BooleanField()

    class Meta:
        managed = False
        db_table = 'blog_blogpost'


class BseFunds(models.Model):
    id = models.BigAutoField(primary_key=True)
    isin = models.CharField(unique=True, max_length=32)
    bse_code = models.CharField(max_length=32)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    purchase_end_date = models.DateField(blank=True, null=True)
    sip_registration_allowed = models.BooleanField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'bse_funds'


class BseLumpsumOrders(models.Model):
    id = models.BigAutoField(primary_key=True)
    amount = models.FloatField()
    folio = models.CharField(max_length=255)
    order_unique_id = models.CharField(max_length=255)
    order_id = models.CharField(max_length=255)
    status = models.CharField(max_length=32)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    ucc = models.ForeignKey('BseUcc', models.DO_NOTHING)
    scheme = models.ForeignKey(BseFunds, models.DO_NOTHING)
    vendor_status = models.CharField(max_length=64)
    two_fa_url = models.CharField(max_length=1024)
    vendor_response = models.JSONField()

    class Meta:
        managed = False
        db_table = 'bse_lumpsum_orders'


class BseMandates(models.Model):
    id = models.BigAutoField(primary_key=True)
    mandate_id = models.CharField(max_length=255)
    mandate_type = models.CharField(max_length=8)
    amount = models.FloatField(blank=True, null=True)
    start_date = models.DateField(blank=True, null=True)
    valid_till = models.DateField(blank=True, null=True)
    reg_date = models.DateField(blank=True, null=True)
    status = models.CharField(max_length=32)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    bank = models.ForeignKey('BseUserBank', models.DO_NOTHING)
    ucc = models.ForeignKey('BseUcc', models.DO_NOTHING)
    vendor_status = models.CharField(max_length=64)
    auth_url = models.CharField(max_length=1024)

    class Meta:
        managed = False
        db_table = 'bse_mandates'


class BseRedemptionOrders(models.Model):
    id = models.BigAutoField(primary_key=True)
    folio_number = models.CharField(max_length=255)
    amount = models.FloatField()
    reference_id = models.CharField(max_length=255)
    vendor_order_id = models.CharField(max_length=255)
    status = models.CharField(max_length=32)
    two_fa_url = models.CharField(max_length=1024)
    vendor_response = models.JSONField()
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    scheme = models.ForeignKey(BseFunds, models.DO_NOTHING)
    ucc = models.ForeignKey('BseUcc', models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'bse_redemption_orders'


class BseSipOrders(models.Model):
    id = models.BigAutoField(primary_key=True)
    amount = models.FloatField()
    transaction_date = models.IntegerField()
    reference_id = models.CharField(max_length=255)
    vendor_order_id = models.CharField(max_length=255)
    status = models.CharField(max_length=32)
    two_fa_url = models.CharField(max_length=1024)
    vendor_response = models.JSONField()
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    mandate = models.ForeignKey(BseMandates, models.DO_NOTHING)
    scheme = models.ForeignKey(BseFunds, models.DO_NOTHING)
    ucc = models.ForeignKey('BseUcc', models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'bse_sip_orders'


class BseStpOrders(models.Model):
    id = models.BigAutoField(primary_key=True)
    folio_number = models.CharField(max_length=255)
    amount = models.FloatField()
    transaction_date = models.IntegerField()
    installment_count = models.IntegerField()
    reference_id = models.CharField(max_length=255)
    vendor_order_id = models.CharField(max_length=255)
    status = models.CharField(max_length=32)
    two_fa_url = models.CharField(max_length=1024)
    vendor_response = models.JSONField()
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    destination_scheme = models.ForeignKey(BseFunds, models.DO_NOTHING)
    source_scheme = models.ForeignKey(BseFunds, models.DO_NOTHING, related_name='bsestporders_source_scheme_set')
    ucc = models.ForeignKey('BseUcc', models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'bse_stp_orders'


class BseSwitchOrders(models.Model):
    id = models.BigAutoField(primary_key=True)
    folio_number = models.CharField(max_length=255)
    amount = models.FloatField()
    reference_id = models.CharField(max_length=255)
    vendor_order_id = models.CharField(max_length=255)
    status = models.CharField(max_length=32)
    two_fa_url = models.CharField(max_length=1024)
    vendor_response = models.JSONField()
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    destination_scheme = models.ForeignKey(BseFunds, models.DO_NOTHING)
    source_scheme = models.ForeignKey(BseFunds, models.DO_NOTHING, related_name='bseswitchorders_source_scheme_set')
    ucc = models.ForeignKey('BseUcc', models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'bse_switch_orders'


class BseSwpOrders(models.Model):
    id = models.BigAutoField(primary_key=True)
    folio_number = models.CharField(max_length=255)
    amount = models.FloatField()
    transaction_date = models.IntegerField()
    installment_count = models.IntegerField()
    reference_id = models.CharField(max_length=255)
    vendor_order_id = models.CharField(max_length=255)
    status = models.CharField(max_length=32)
    two_fa_url = models.CharField(max_length=1024)
    vendor_response = models.JSONField()
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    source_scheme = models.ForeignKey(BseFunds, models.DO_NOTHING)
    ucc = models.ForeignKey('BseUcc', models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'bse_swp_orders'


class BseUcc(models.Model):
    id = models.BigAutoField(primary_key=True)
    account_type = models.CharField(max_length=20)
    client_code = models.CharField(unique=True, max_length=64)
    member_code = models.CharField(max_length=32)
    parent_client_code = models.CharField(max_length=64)
    holding_nature = models.CharField(max_length=8)
    is_multi_ucc = models.BooleanField()
    tax_code = models.CharField(max_length=8)
    rdmp_idcw_pay_mode = models.CharField(max_length=8)
    is_client_physical = models.BooleanField()
    is_client_demat = models.BooleanField()
    is_nomination_opted = models.BooleanField()
    nominee_soa = models.BooleanField()
    nomination_auth_mode = models.CharField(max_length=8)
    comm_mode = models.CharField(max_length=8)
    onboarding = models.CharField(max_length=8)
    status = models.CharField(max_length=32)
    vendor_status = models.CharField(max_length=32)
    number_2fa_url = models.CharField(db_column='2fa_url', max_length=1024)  # Field renamed because it wasn't a valid Python identifier.
    vendor_response = models.JSONField()
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    user = models.ForeignKey('UsersCustomuser', models.DO_NOTHING, blank=True, null=True)
    holders_list = models.JSONField()
    account_name = models.CharField(max_length=80)

    class Meta:
        managed = False
        db_table = 'bse_ucc'


class BseUser(models.Model):
    id = models.BigAutoField(primary_key=True)
    email = models.CharField(max_length=255)
    mobile = models.CharField(max_length=32)
    is_email_verified = models.BooleanField()
    is_mobile_verified = models.BooleanField()
    first_name = models.CharField(max_length=255)
    middle_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    gender = models.CharField(max_length=64)
    date_of_birth = models.CharField(max_length=64)
    country_of_birth = models.CharField(max_length=128)
    place_of_birth = models.CharField(max_length=255)
    nationality = models.CharField(max_length=128)
    occupation = models.CharField(max_length=255)
    source_of_wealth = models.CharField(max_length=255)
    annual_income = models.CharField(max_length=128)
    is_pep = models.BooleanField()
    created_at = models.DateField()
    updated_at = models.DateField()
    status = models.CharField(max_length=32)

    class Meta:
        managed = False
        db_table = 'bse_user'


class BseUser2(models.Model):
    id = models.BigAutoField(primary_key=True)
    phone_number = models.CharField(max_length=20)
    name = models.CharField(max_length=255)
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    full_name = models.CharField(max_length=255)
    email = models.CharField(max_length=255, blank=True, null=True)
    gender = models.CharField(max_length=20)
    dob = models.DateField(blank=True, null=True)
    aadhaar_number = models.CharField(max_length=32)
    pan_number = models.CharField(max_length=32)
    address_line1 = models.CharField(max_length=255)
    address_line2 = models.CharField(max_length=255)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    pincode = models.CharField(max_length=20)
    country = models.CharField(max_length=100)
    place_of_birth = models.CharField(max_length=255)
    country_of_birth = models.CharField(max_length=128)
    father_name = models.CharField(max_length=255)
    spouse_name = models.CharField(max_length=255)
    occupation = models.CharField(max_length=255)
    occ_code = models.CharField(max_length=255)
    income_slab = models.CharField(max_length=255)
    is_pep = models.BooleanField()
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    user = models.ForeignKey('UsersCustomuser', models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'bse_user_2'


class BseUserBank(models.Model):
    id = models.BigAutoField(primary_key=True)
    phone_number = models.CharField(max_length=20)
    account_holder_name = models.CharField(max_length=255)
    account_number = models.CharField(max_length=64)
    ifsc_code = models.CharField(max_length=32)
    account_type = models.CharField(max_length=32)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    user = models.ForeignKey('UsersCustomuser', models.DO_NOTHING, blank=True, null=True)
    is_default = models.BooleanField()

    class Meta:
        managed = False
        db_table = 'bse_user_bank'


class BseUserNominee(models.Model):
    id = models.BigAutoField(primary_key=True)
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    dob = models.DateField(blank=True, null=True)
    contact_number = models.CharField(max_length=20)
    contact_email = models.CharField(max_length=255, blank=True, null=True)
    same_as_investor_address = models.BooleanField()
    address_line1 = models.CharField(max_length=255)
    address_line2 = models.CharField(max_length=255)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    pincode = models.CharField(max_length=20)
    country = models.CharField(max_length=100)
    allocation_percent = models.IntegerField()
    relation_code = models.IntegerField()
    relation_label = models.CharField(max_length=64)
    pan_number = models.CharField(max_length=32)
    guardian_first_name = models.CharField(max_length=255)
    guardian_last_name = models.CharField(max_length=255)
    guardian_dob = models.DateField(blank=True, null=True)
    guardian_pan = models.CharField(max_length=32)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    user = models.ForeignKey('UsersCustomuser', models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'bse_user_nominee'


class CareersJobapplication(models.Model):
    id = models.BigAutoField(primary_key=True)
    role = models.CharField(max_length=150)
    role_id = models.CharField(max_length=100)
    name = models.CharField(max_length=100)
    email = models.CharField(max_length=150)
    linkedin_url = models.CharField(max_length=300)
    portfolio_url = models.CharField(max_length=300)
    notice_period = models.CharField(max_length=40)
    why_octaraa = models.TextField()
    cv = models.CharField(max_length=100)
    status = models.CharField(max_length=20)
    notes = models.TextField()
    email_sent = models.BooleanField()
    created_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'careers_jobapplication'


class CybrillaBankAccountLookup(models.Model):
    id = models.CharField(primary_key=True, max_length=255)
    phone_number = models.CharField(max_length=20)
    account_holder_name = models.CharField(max_length=255, blank=True, null=True)
    account_number = models.CharField(max_length=64, blank=True, null=True)
    ifsc_code = models.CharField(max_length=32, blank=True, null=True)
    account_type = models.CharField(max_length=32, blank=True, null=True)
    created_at = models.DateTimeField()
    user = models.ForeignKey('UsersCustomuser', models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'cybrilla_bank_account_lookup'


class CybrillaCustomerDataLookup(models.Model):
    id = models.CharField(primary_key=True, max_length=255)
    source_ref_id = models.CharField(unique=True, max_length=255)
    status = models.CharField(max_length=32)
    phone_number = models.CharField(max_length=20)
    name = models.CharField(max_length=255, blank=True, null=True)
    first_name = models.CharField(max_length=255, blank=True, null=True)
    last_name = models.CharField(max_length=255, blank=True, null=True)
    full_name = models.CharField(max_length=255, blank=True, null=True)
    email = models.CharField(max_length=255, blank=True, null=True)
    gender = models.CharField(max_length=20, blank=True, null=True)
    dob = models.DateField(blank=True, null=True)
    aadhaar_number = models.CharField(max_length=32, blank=True, null=True)
    pan_number = models.CharField(max_length=32, blank=True, null=True)
    address_line1 = models.CharField(max_length=255, blank=True, null=True)
    address_line2 = models.CharField(max_length=255, blank=True, null=True)
    city = models.CharField(max_length=100, blank=True, null=True)
    state = models.CharField(max_length=100, blank=True, null=True)
    pincode = models.CharField(max_length=20, blank=True, null=True)
    country = models.CharField(max_length=100, blank=True, null=True)
    customer_id = models.CharField(max_length=255, blank=True, null=True)
    consent_text = models.TextField(blank=True, null=True)
    consent_mode = models.CharField(max_length=50, blank=True, null=True)
    consent_ip_address = models.CharField(max_length=64, blank=True, null=True)
    consent_collected_at = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField()
    successful_at = models.DateTimeField(blank=True, null=True)
    failed_at = models.DateTimeField(blank=True, null=True)
    expires_at = models.DateTimeField(blank=True, null=True)
    error_code = models.CharField(max_length=128, blank=True, null=True)
    error_message = models.TextField(blank=True, null=True)
    data = models.JSONField(blank=True, null=True)
    response_payload = models.JSONField()
    user = models.ForeignKey('UsersCustomuser', models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'cybrilla_customer_data_lookup'


class DirectFundNav(models.Model):
    id = models.BigAutoField(primary_key=True)
    isin = models.CharField(unique=True, max_length=32)
    scheme_code = models.CharField(max_length=16)
    scheme_name = models.CharField(max_length=255)
    regular_isin = models.CharField(max_length=32)
    daily_nav = models.FloatField(blank=True, null=True)
    nav_date = models.DateField(blank=True, null=True)
    one_day_difference = models.FloatField(blank=True, null=True)
    nav_data = models.JSONField()
    history_loaded = models.BooleanField()
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'direct_fund_nav'


class DjangoAdminLog(models.Model):
    action_time = models.DateTimeField()
    object_id = models.TextField(blank=True, null=True)
    object_repr = models.CharField(max_length=200)
    action_flag = models.SmallIntegerField()
    change_message = models.TextField()
    content_type = models.ForeignKey('DjangoContentType', models.DO_NOTHING, blank=True, null=True)
    user = models.ForeignKey('UsersCustomuser', models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'django_admin_log'


class DjangoContentType(models.Model):
    app_label = models.CharField(max_length=100)
    model = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'django_content_type'
        unique_together = (('app_label', 'model'),)


class DjangoMigrations(models.Model):
    id = models.BigAutoField(primary_key=True)
    app = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    applied = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'django_migrations'


class DjangoSession(models.Model):
    session_key = models.CharField(primary_key=True, max_length=40)
    session_data = models.TextField()
    expire_date = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'django_session'


class ExitLoad(models.Model):
    id = models.BigAutoField(primary_key=True)
    breakpoint_unit = models.CharField(max_length=64)
    low_breakpoint = models.IntegerField()
    high_breakpoint = models.IntegerField()
    exit_load = models.FloatField()
    fund = models.ForeignKey('FundTable', models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'exit_load'


class FixerraCelerytasklog(models.Model):
    id = models.BigAutoField(primary_key=True)
    task_name = models.CharField(max_length=50)
    status = models.CharField(max_length=20)
    triggered_by = models.CharField(max_length=50)
    users_queued = models.IntegerField(blank=True, null=True)
    fixerra_user_id = models.CharField(max_length=120, blank=True, null=True)
    fds_synced = models.IntegerField(blank=True, null=True)
    error = models.TextField(blank=True, null=True)
    started_at = models.DateTimeField()
    finished_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'fixerra_celerytasklog'


class FixerraFdbank(models.Model):
    id = models.BigAutoField(primary_key=True)
    name = models.CharField(max_length=150)
    logo = models.CharField(max_length=1024, blank=True, null=True)
    interest_rate = models.DecimalField(max_digits=5, decimal_places=2)
    is_active = models.BooleanField()
    display_order = models.IntegerField(unique=True, blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'fixerra_fdbank'


class FixerraFdclickevent(models.Model):
    id = models.BigAutoField(primary_key=True)
    issuer = models.CharField(max_length=10)
    amount = models.BigIntegerField(blank=True, null=True)
    tenure = models.IntegerField(blank=True, null=True)
    payout = models.CharField(max_length=20)
    senior = models.BooleanField()
    campaign = models.CharField(max_length=100)
    utm_source = models.CharField(max_length=100)
    utm_medium = models.CharField(max_length=100)
    utm_content = models.CharField(max_length=100)
    referrer = models.CharField(max_length=500)
    created_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'fixerra_fdclickevent'


class FixerraFdratesnapshot(models.Model):
    id = models.BigAutoField(primary_key=True)
    issuers = models.JSONField()
    skipped = models.JSONField()
    content_hash = models.CharField(max_length=64)
    created_at = models.DateTimeField()
    checked_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'fixerra_fdratesnapshot'


class FixerraFdtransaction(models.Model):
    id = models.BigAutoField(primary_key=True)
    transaction_id = models.CharField(unique=True, max_length=100)
    fixerra_user_id = models.CharField(max_length=120)
    mapped_at = models.DateTimeField(blank=True, null=True)
    issuer_name = models.CharField(max_length=200, blank=True, null=True)
    f_code = models.CharField(max_length=20, blank=True, null=True)
    investment_amount = models.DecimalField(max_digits=14, decimal_places=2, blank=True, null=True)
    current_amount = models.DecimalField(max_digits=14, decimal_places=2, blank=True, null=True)
    product_interest = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    investment_date = models.DateTimeField(blank=True, null=True)
    maturity_date = models.DateTimeField(blank=True, null=True)
    transaction_status = models.CharField(max_length=50, blank=True, null=True)
    holding_status = models.CharField(max_length=50, blank=True, null=True)
    is_active = models.BooleanField(blank=True, null=True)
    is_mapped = models.BooleanField()
    synced_at = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    goal = models.ForeignKey('UsersGoal', models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'fixerra_fdtransaction'


class FixerraFixerrauserlog(models.Model):
    id = models.BigAutoField(primary_key=True)
    phone = models.CharField(max_length=20)
    request = models.JSONField(blank=True, null=True)
    response = models.JSONField(blank=True, null=True)
    status = models.BooleanField()
    created_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'fixerra_fixerrauserlog'


class FixerraFixerrawebhookevent(models.Model):
    id = models.BigAutoField(primary_key=True)
    event_id = models.CharField(unique=True, max_length=100)
    f_partner_user_id = models.CharField(max_length=120)
    state = models.CharField(max_length=50)
    sub_state = models.CharField(max_length=50)
    status = models.CharField(max_length=50, blank=True, null=True)
    payload = models.JSONField()
    event_timestamp = models.DateTimeField()
    processed = models.BooleanField()
    processed_at = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'fixerra_fixerrawebhookevent'


class FolioPerformance(models.Model):
    id = models.BigAutoField(primary_key=True)
    performance_object = models.JSONField()
    returns_1m = models.FloatField()
    returns_3m = models.FloatField()
    returns_1y = models.FloatField()
    cagr_3y = models.FloatField()
    cagr_5y = models.FloatField()
    created_at = models.DateField()
    updated_at = models.DateField()
    folio = models.ForeignKey('FolioTable', models.DO_NOTHING)
    user = models.ForeignKey(BseUser, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'folio_performance'


class FolioTable(models.Model):
    id = models.BigAutoField(primary_key=True)
    folio_type = models.CharField(max_length=16)
    folio_number = models.CharField(max_length=128)
    fund_isin = models.CharField(max_length=64)
    invested_amount = models.FloatField()
    current_value = models.FloatField()
    one_day_change = models.FloatField()
    avg_nav = models.FloatField()
    created_at = models.DateField()
    updated_at = models.DateField()
    user = models.ForeignKey(BseUser, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'folio_table'


class FundHoldings(models.Model):
    id = models.BigAutoField(primary_key=True)
    holding_name = models.CharField(max_length=256)
    weightage = models.FloatField(blank=True, null=True)
    shares = models.FloatField(blank=True, null=True)
    holdings_isin = models.CharField(max_length=64)
    market_value = models.FloatField(blank=True, null=True)
    sector = models.CharField(max_length=256)
    industry = models.CharField(max_length=256)
    holding_type = models.CharField(max_length=32)
    holding_type_code = models.CharField(max_length=16)
    fund = models.ForeignKey('FundTable', models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'fund_holdings'


class FundManagers(models.Model):
    id = models.BigAutoField(primary_key=True)
    manager_name = models.CharField(max_length=256)
    start_date = models.CharField(max_length=64)
    tenure = models.FloatField()
    is_lead = models.BooleanField()
    fund = models.ForeignKey('FundTable', models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'fund_managers'


class FundNav(models.Model):
    id = models.BigAutoField(primary_key=True)
    daily_nav = models.FloatField(blank=True, null=True)
    one_day_difference = models.FloatField(blank=True, null=True)
    nav_data = models.JSONField()
    fund = models.OneToOneField('FundTable', models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'fund_nav'


class FundPerformance(models.Model):
    id = models.BigAutoField(primary_key=True)
    return_1d = models.FloatField(blank=True, null=True)
    return_1w = models.FloatField(blank=True, null=True)
    return_1m = models.FloatField(blank=True, null=True)
    return_2m = models.FloatField(blank=True, null=True)
    return_3m = models.FloatField(blank=True, null=True)
    return_6m = models.FloatField(blank=True, null=True)
    return_1y = models.FloatField(blank=True, null=True)
    return_2y = models.FloatField(blank=True, null=True)
    return_3y = models.FloatField(blank=True, null=True)
    return_4y = models.FloatField(blank=True, null=True)
    return_5y = models.FloatField(blank=True, null=True)
    return_6y = models.FloatField(blank=True, null=True)
    return_7y = models.FloatField(blank=True, null=True)
    return_8y = models.FloatField(blank=True, null=True)
    return_9y = models.FloatField(blank=True, null=True)
    return_10y = models.FloatField(blank=True, null=True)
    return_15y = models.FloatField(blank=True, null=True)
    return_20y = models.FloatField(blank=True, null=True)
    created_at = models.DateField()
    updated_at = models.DateField()
    fund = models.OneToOneField('FundTable', models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'fund_performance'


class FundStats(models.Model):
    id = models.BigAutoField(primary_key=True)
    arf_net_expense_ratio = models.FloatField(blank=True, null=True)
    annual_report_turnover_ratio = models.FloatField(blank=True, null=True)
    pb_ratio_ttm_long = models.FloatField(blank=True, null=True)
    pc_ratio_ttm_long = models.FloatField(blank=True, null=True)
    pe_ratio_ttm_long = models.FloatField(blank=True, null=True)
    ps_ratio_ttm_long = models.FloatField(blank=True, null=True)
    alpha_1y = models.FloatField(blank=True, null=True)
    alpha_3y = models.FloatField(blank=True, null=True)
    alpha_5y = models.FloatField(blank=True, null=True)
    alpha_10y = models.FloatField(blank=True, null=True)
    alpha_15y = models.FloatField(blank=True, null=True)
    alpha_20y = models.FloatField(blank=True, null=True)
    batting_average_1y = models.FloatField(blank=True, null=True)
    batting_average_3y = models.FloatField(blank=True, null=True)
    batting_average_5y = models.FloatField(blank=True, null=True)
    batting_average_10y = models.FloatField(blank=True, null=True)
    batting_average_15y = models.FloatField(blank=True, null=True)
    batting_average_20y = models.FloatField(blank=True, null=True)
    beta_1y = models.FloatField(blank=True, null=True)
    beta_3y = models.FloatField(blank=True, null=True)
    beta_5y = models.FloatField(blank=True, null=True)
    beta_10y = models.FloatField(blank=True, null=True)
    beta_15y = models.FloatField(blank=True, null=True)
    beta_20y = models.FloatField(blank=True, null=True)
    capture_ratio_upside_1y = models.FloatField(blank=True, null=True)
    capture_ratio_upside_3y = models.FloatField(blank=True, null=True)
    capture_ratio_upside_5y = models.FloatField(blank=True, null=True)
    capture_ratio_upside_10y = models.FloatField(blank=True, null=True)
    capture_ratio_upside_15y = models.FloatField(blank=True, null=True)
    capture_ratio_upside_20y = models.FloatField(blank=True, null=True)
    correlation_1y = models.FloatField(blank=True, null=True)
    correlation_3y = models.FloatField(blank=True, null=True)
    correlation_5y = models.FloatField(blank=True, null=True)
    correlation_10y = models.FloatField(blank=True, null=True)
    correlation_15y = models.FloatField(blank=True, null=True)
    correlation_20y = models.FloatField(blank=True, null=True)
    information_ratio_1y = models.FloatField(blank=True, null=True)
    information_ratio_3y = models.FloatField(blank=True, null=True)
    information_ratio_5y = models.FloatField(blank=True, null=True)
    information_ratio_10y = models.FloatField(blank=True, null=True)
    information_ratio_15y = models.FloatField(blank=True, null=True)
    information_ratio_20y = models.FloatField(blank=True, null=True)
    rsquared_1y = models.FloatField(blank=True, null=True)
    rsquared_3y = models.FloatField(blank=True, null=True)
    rsquared_5y = models.FloatField(blank=True, null=True)
    rsquared_10y = models.FloatField(blank=True, null=True)
    rsquared_15y = models.FloatField(blank=True, null=True)
    rsquared_20y = models.FloatField(blank=True, null=True)
    tracking_error_1y = models.FloatField(blank=True, null=True)
    tracking_error_3y = models.FloatField(blank=True, null=True)
    tracking_error_5y = models.FloatField(blank=True, null=True)
    tracking_error_10y = models.FloatField(blank=True, null=True)
    tracking_error_15y = models.FloatField(blank=True, null=True)
    tracking_error_20y = models.FloatField(blank=True, null=True)
    treynor_ratio_1y = models.FloatField(blank=True, null=True)
    treynor_ratio_3y = models.FloatField(blank=True, null=True)
    treynor_ratio_5y = models.FloatField(blank=True, null=True)
    treynor_ratio_10y = models.FloatField(blank=True, null=True)
    treynor_ratio_15y = models.FloatField(blank=True, null=True)
    treynor_ratio_20y = models.FloatField(blank=True, null=True)
    kurtosis_1y = models.FloatField(blank=True, null=True)
    kurtosis_3y = models.FloatField(blank=True, null=True)
    kurtosis_5y = models.FloatField(blank=True, null=True)
    kurtosis_10y = models.FloatField(blank=True, null=True)
    kurtosis_15y = models.FloatField(blank=True, null=True)
    kurtosis_20y = models.FloatField(blank=True, null=True)
    mean_1y = models.FloatField(blank=True, null=True)
    mean_3y = models.FloatField(blank=True, null=True)
    mean_5y = models.FloatField(blank=True, null=True)
    mean_10y = models.FloatField(blank=True, null=True)
    mean_15y = models.FloatField(blank=True, null=True)
    mean_20y = models.FloatField(blank=True, null=True)
    sharpe_ratio_1y = models.FloatField(blank=True, null=True)
    sharpe_ratio_3y = models.FloatField(blank=True, null=True)
    sharpe_ratio_5y = models.FloatField(blank=True, null=True)
    sharpe_ratio_10y = models.FloatField(blank=True, null=True)
    sharpe_ratio_15y = models.FloatField(blank=True, null=True)
    sharpe_ratio_20y = models.FloatField(blank=True, null=True)
    skewness_1y = models.FloatField(blank=True, null=True)
    skewness_3y = models.FloatField(blank=True, null=True)
    skewness_5y = models.FloatField(blank=True, null=True)
    skewness_10y = models.FloatField(blank=True, null=True)
    skewness_15y = models.FloatField(blank=True, null=True)
    skewness_20y = models.FloatField(blank=True, null=True)
    sortino_ratio_1y = models.FloatField(blank=True, null=True)
    sortino_ratio_3y = models.FloatField(blank=True, null=True)
    sortino_ratio_5y = models.FloatField(blank=True, null=True)
    sortino_ratio_10y = models.FloatField(blank=True, null=True)
    sortino_ratio_15y = models.FloatField(blank=True, null=True)
    sortino_ratio_20y = models.FloatField(blank=True, null=True)
    std_dev_1y = models.FloatField(blank=True, null=True)
    std_dev_3y = models.FloatField(blank=True, null=True)
    std_dev_5y = models.FloatField(blank=True, null=True)
    std_dev_10y = models.FloatField(blank=True, null=True)
    std_dev_15y = models.FloatField(blank=True, null=True)
    std_dev_20y = models.FloatField(blank=True, null=True)
    category_rank_1m = models.IntegerField(blank=True, null=True)
    category_rank_2m = models.IntegerField(blank=True, null=True)
    category_rank_3m = models.IntegerField(blank=True, null=True)
    category_rank_6m = models.IntegerField(blank=True, null=True)
    category_rank_9m = models.IntegerField(blank=True, null=True)
    category_rank_1y = models.IntegerField(blank=True, null=True)
    category_rank_2y = models.IntegerField(blank=True, null=True)
    category_rank_3y = models.IntegerField(blank=True, null=True)
    category_rank_4y = models.IntegerField(blank=True, null=True)
    category_rank_5y = models.IntegerField(blank=True, null=True)
    category_rank_6y = models.IntegerField(blank=True, null=True)
    category_rank_7y = models.IntegerField(blank=True, null=True)
    category_rank_8y = models.IntegerField(blank=True, null=True)
    category_rank_9y = models.IntegerField(blank=True, null=True)
    category_rank_10y = models.IntegerField(blank=True, null=True)
    category_rank_15y = models.IntegerField(blank=True, null=True)
    category_rank_20y = models.IntegerField(blank=True, null=True)
    india_fund_risk_level = models.CharField(max_length=128)
    created_at = models.DateField()
    updated_at = models.DateField()
    fund = models.OneToOneField('FundTable', models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'fund_stats'


class FundTable(models.Model):
    id = models.BigAutoField(primary_key=True)
    fund_name = models.CharField(max_length=256)
    fund_isin = models.CharField(unique=True, max_length=64)
    broad_category = models.CharField(max_length=256)
    sub_category = models.CharField(max_length=256)
    min_investment = models.FloatField()
    min_redemption = models.FloatField()
    min_sip = models.FloatField()
    min_tenure = models.IntegerField()
    is_active = models.BooleanField()
    aum = models.FloatField()
    created_at = models.DateField()
    updated_at = models.DateField()
    amc = models.ForeignKey(AmcTable, models.DO_NOTHING)
    dividend_yield = models.FloatField()
    min_additional = models.FloatField()
    nav_52_high = models.FloatField()
    nav_52_low = models.FloatField()
    tax_implications = models.TextField()
    category_description = models.TextField()
    category_icon = models.CharField(max_length=512)
    category_sub_group = models.CharField(max_length=256)
    category_bg_hex = models.CharField(max_length=16)
    category_hex = models.CharField(max_length=16)

    class Meta:
        managed = False
        db_table = 'fund_table'


class LumpsumPurchases(models.Model):
    id = models.BigAutoField(primary_key=True)
    fund_isin = models.CharField(max_length=64)
    amount = models.FloatField()
    investment_id = models.CharField(max_length=255)
    payment_id = models.CharField(max_length=255)
    status = models.CharField(max_length=16)
    current_nav = models.FloatField()
    created_at = models.DateField()
    updated_at = models.DateField()
    bank = models.ForeignKey('UserBank', models.DO_NOTHING)
    folio = models.ForeignKey(FolioTable, models.DO_NOTHING, blank=True, null=True)
    user = models.ForeignKey(BseUser, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'lumpsum_purchases'


class Mandates(models.Model):
    id = models.BigAutoField(primary_key=True)
    mandate_name = models.CharField(max_length=255)
    mandate_limit = models.FloatField()
    valid_till = models.DateField()
    status = models.CharField(max_length=16)
    created_at = models.DateField()
    updated_at = models.DateField()
    bank = models.ForeignKey('UserBank', models.DO_NOTHING)
    user = models.ForeignKey(BseUser, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'mandates'


class MfCentralUser(models.Model):
    id = models.BigAutoField(primary_key=True)
    public_id = models.UUIDField(unique=True)
    pan = models.CharField(max_length=16)
    mobile = models.CharField(max_length=20)
    email = models.CharField(max_length=255)
    req_id = models.CharField(max_length=128)
    beneficiary_id = models.UUIDField(blank=True, null=True)
    user = models.ForeignKey('UsersCustomuser', models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'mf_central_user'


class NetWorthNetworthasset(models.Model):
    id = models.UUIDField(primary_key=True)
    owner_kind = models.CharField(max_length=12)
    is_deleted = models.BooleanField()
    deleted_at = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    category = models.CharField(max_length=20)
    name = models.CharField(max_length=120)
    current_value = models.DecimalField(max_digits=16, decimal_places=2)
    rate_pct = models.DecimalField(max_digits=7, decimal_places=3, blank=True, null=True)
    monthly_contribution = models.DecimalField(max_digits=16, decimal_places=2, blank=True, null=True)
    purchase_cost = models.DecimalField(max_digits=16, decimal_places=2, blank=True, null=True)
    years_held = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    net_monthly_rent = models.DecimalField(max_digits=16, decimal_places=2, blank=True, null=True)
    hold_at_current_value = models.BooleanField()
    household = models.ForeignKey('UsersCustomuser', models.DO_NOTHING)
    owner_member = models.ForeignKey('UsersFamilymember', models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'net_worth_networthasset'


class NetWorthNetworthauditlog(models.Model):
    id = models.BigAutoField(primary_key=True)
    entity_type = models.CharField(max_length=12)
    entity_id = models.CharField(max_length=64)
    action = models.CharField(max_length=20)
    before = models.JSONField(blank=True, null=True)
    after = models.JSONField(blank=True, null=True)
    created_at = models.DateTimeField()
    actor = models.ForeignKey('UsersCustomuser', models.DO_NOTHING, blank=True, null=True)
    household = models.ForeignKey('UsersCustomuser', models.DO_NOTHING, related_name='networthnetworthauditlog_household_set')

    class Meta:
        managed = False
        db_table = 'net_worth_networthauditlog'


class NetWorthNetworthliability(models.Model):
    id = models.UUIDField(primary_key=True)
    owner_kind = models.CharField(max_length=12)
    is_deleted = models.BooleanField()
    deleted_at = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    loan_type = models.CharField(max_length=24)
    description = models.CharField(max_length=120, blank=True, null=True)
    outstanding_principal = models.DecimalField(max_digits=16, decimal_places=2)
    interest_rate_pct = models.DecimalField(max_digits=6, decimal_places=3)
    emi = models.DecimalField(max_digits=16, decimal_places=2, blank=True, null=True)
    tenure_months = models.IntegerField(blank=True, null=True)
    household = models.ForeignKey('UsersCustomuser', models.DO_NOTHING)
    owner_member = models.ForeignKey('UsersFamilymember', models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'net_worth_networthliability'


class NetWorthNetworthprofile(models.Model):
    id = models.BigAutoField(primary_key=True)
    age = models.SmallIntegerField(blank=True, null=True)
    annual_income = models.DecimalField(max_digits=16, decimal_places=2, blank=True, null=True)
    monthly_expenses = models.DecimalField(max_digits=16, decimal_places=2, blank=True, null=True)
    inflation_pct = models.DecimalField(max_digits=5, decimal_places=2)
    confirmed_no_loans_on = models.DateField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    household = models.OneToOneField('UsersCustomuser', models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'net_worth_networthprofile'


class NotificationsDevicetoken(models.Model):
    id = models.BigAutoField(primary_key=True)
    token = models.CharField(unique=True, max_length=512)
    platform = models.CharField(max_length=10)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    user = models.ForeignKey('UsersCustomuser', models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'notifications_devicetoken'


class PopupsPopup(models.Model):
    id = models.BigAutoField(primary_key=True)
    title = models.CharField(max_length=255)
    description = models.TextField()
    image = models.CharField(max_length=1024, blank=True, null=True)
    page_url = models.CharField(max_length=500)
    cta_text = models.CharField(max_length=120)
    cta_url = models.CharField(max_length=500)
    is_active = models.BooleanField()
    order = models.IntegerField()
    frequency = models.IntegerField()
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    duration = models.IntegerField()
    cta_time = models.IntegerField()
    display_in_center = models.BooleanField()
    full_screen_display = models.BooleanField()
    force_cta = models.BooleanField()

    class Meta:
        managed = False
        db_table = 'popups_popup'


class Redemptions(models.Model):
    id = models.BigAutoField(primary_key=True)
    amount = models.FloatField()
    is_full_redemption = models.BooleanField()
    redemption_id = models.CharField(max_length=255)
    status = models.CharField(max_length=16)
    created_at = models.DateField()
    updated_at = models.DateField()
    folio = models.ForeignKey(FolioTable, models.DO_NOTHING)
    user = models.ForeignKey(BseUser, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'redemptions'


class SamairaAiDocumentchunk(models.Model):
    id = models.BigAutoField(primary_key=True)
    chunk_id = models.CharField(unique=True, max_length=100)
    text = models.TextField()
    parent_text = models.TextField()
    page_number = models.IntegerField(blank=True, null=True)
    document = models.ForeignKey('SamairaAiKnowledgedocument', models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'samaira_ai_documentchunk'


class SamairaAiKnowledgedocument(models.Model):
    id = models.BigAutoField(primary_key=True)
    title = models.CharField(max_length=255)
    file = models.CharField(max_length=100)
    uploaded_at = models.DateTimeField()
    is_processed = models.BooleanField()
    error_log = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'samaira_ai_knowledgedocument'


class SamairaAiLivecallstat(models.Model):
    id = models.BigAutoField(primary_key=True)
    started_at = models.DateTimeField()
    seconds = models.IntegerField()
    questions = models.IntegerField()
    language = models.CharField(max_length=40)
    scripts = models.JSONField()
    cards = models.JSONField()
    invest_taps = models.IntegerField()
    booking_taps = models.IntegerField()
    shares = models.IntegerField()
    gaps = models.IntegerField()
    gap_ms = models.IntegerField()
    first_audio_ms = models.IntegerField(blank=True, null=True)
    end_reason = models.CharField(max_length=20)
    user = models.ForeignKey('UsersCustomuser', models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'samaira_ai_livecallstat'


class SamairaAiRagconversation(models.Model):
    id = models.UUIDField(primary_key=True)
    is_pinned = models.BooleanField()
    title = models.CharField(max_length=150)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    user = models.ForeignKey('UsersCustomuser', models.DO_NOTHING, blank=True, null=True)
    guest = models.ForeignKey('SamairaAiSupportguestuser', models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'samaira_ai_ragconversation'


class SamairaAiRagmessage(models.Model):
    is_pinned = models.BooleanField()
    reaction = models.CharField(max_length=10, blank=True, null=True)
    id = models.BigAutoField(primary_key=True)
    role = models.CharField(max_length=10)
    reaction_at = models.DateTimeField(blank=True, null=True)
    content = models.TextField()
    created_at = models.DateTimeField()
    conversation = models.ForeignKey(SamairaAiRagconversation, models.DO_NOTHING)
    reaction_by_user = models.ForeignKey('UsersCustomuser', models.DO_NOTHING, blank=True, null=True)
    reaction_by_guest = models.ForeignKey('SamairaAiSupportguestuser', models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'samaira_ai_ragmessage'


class SamairaAiRagmessagefeedback(models.Model):
    id = models.BigAutoField(primary_key=True)
    rating = models.SmallIntegerField(blank=True, null=True)
    comment = models.TextField()
    question = models.TextField()
    ai_response = models.TextField()
    created_at = models.DateTimeField()
    conversation = models.ForeignKey(SamairaAiRagconversation, models.DO_NOTHING)
    message = models.ForeignKey(SamairaAiRagmessage, models.DO_NOTHING)
    user = models.ForeignKey('UsersCustomuser', models.DO_NOTHING, blank=True, null=True)
    guest = models.ForeignKey('SamairaAiSupportguestuser', models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'samaira_ai_ragmessagefeedback'


class SamairaAiSamairapreference(models.Model):
    id = models.BigAutoField(primary_key=True)
    language = models.CharField(max_length=40)
    updated_at = models.DateTimeField()
    user = models.OneToOneField('UsersCustomuser', models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'samaira_ai_samairapreference'


class SamairaAiSharedconversation(models.Model):
    id = models.BigAutoField(primary_key=True)
    token = models.CharField(unique=True, max_length=64)
    is_active = models.BooleanField()
    created_at = models.DateTimeField()
    expires_at = models.DateTimeField(blank=True, null=True)
    conversation = models.ForeignKey(SamairaAiRagconversation, models.DO_NOTHING)
    created_by = models.ForeignKey('UsersCustomuser', models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'samaira_ai_sharedconversation'


class SamairaAiSpeechcheckrun(models.Model):
    id = models.BigAutoField(primary_key=True)
    ran_at = models.DateTimeField()
    passed = models.IntegerField()
    total = models.IntegerField()
    results = models.JSONField()
    error = models.TextField()

    class Meta:
        managed = False
        db_table = 'samaira_ai_speechcheckrun'


class SamairaAiSupportchatfeedback(models.Model):
    id = models.BigAutoField(primary_key=True)
    rating = models.SmallIntegerField()
    comment = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField()
    conversation = models.OneToOneField('SamairaAiSupportconversation', models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'samaira_ai_supportchatfeedback'


class SamairaAiSupportconversation(models.Model):
    id = models.UUIDField(primary_key=True)
    title = models.CharField(max_length=150)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    user = models.ForeignKey('UsersCustomuser', models.DO_NOTHING, blank=True, null=True)
    guest = models.ForeignKey('SamairaAiSupportguestuser', models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'samaira_ai_supportconversation'


class SamairaAiSupportguestuser(models.Model):
    guest_id = models.UUIDField(primary_key=True)
    created_at = models.DateTimeField()
    last_seen_at = models.DateTimeField()
    ip_address = models.GenericIPAddressField(blank=True, null=True)
    user_agent = models.TextField()
    user = models.ForeignKey('UsersCustomuser', models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'samaira_ai_supportguestuser'


class SamairaAiSupportmessage(models.Model):
    id = models.BigAutoField(primary_key=True)
    role = models.CharField(max_length=10)
    content = models.TextField()
    created_at = models.DateTimeField()
    conversation = models.ForeignKey(SamairaAiSupportconversation, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'samaira_ai_supportmessage'


class SamairaAiSupportticket(models.Model):
    id = models.UUIDField(primary_key=True)
    ticket_number = models.CharField(unique=True, max_length=30)
    subject = models.CharField(max_length=255)
    status = models.CharField(max_length=20)
    resolved_at = models.DateTimeField(blank=True, null=True)
    closed_at = models.DateTimeField(blank=True, null=True)
    is_waiting_confirmation = models.BooleanField()
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    conversation = models.OneToOneField(SamairaAiSupportconversation, models.DO_NOTHING, blank=True, null=True)
    resolution = models.TextField(blank=True, null=True)
    feedback_submitted = models.BooleanField()
    category = models.CharField(max_length=30, blank=True, null=True)
    description = models.TextField()
    escalated_at = models.DateTimeField(blank=True, null=True)
    source = models.CharField(max_length=20)
    unresolved_count = models.SmallIntegerField()
    user = models.ForeignKey('UsersCustomuser', models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'samaira_ai_supportticket'


class SamairaAiSupportticketattachment(models.Model):
    id = models.UUIDField(primary_key=True)
    file_path = models.CharField(max_length=1024)
    file_name = models.CharField(max_length=255)
    file_size = models.IntegerField()
    content_type = models.CharField(max_length=100)
    created_at = models.DateTimeField()
    ticket = models.ForeignKey(SamairaAiSupportticket, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'samaira_ai_supportticketattachment'


class SamairaAiSupportticketsequence(models.Model):
    id = models.BigAutoField(primary_key=True)

    class Meta:
        managed = False
        db_table = 'samaira_ai_supportticketsequence'


class SamairaSamairaconversation(models.Model):
    id = models.UUIDField(primary_key=True)
    title = models.CharField(max_length=140)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    user = models.ForeignKey('UsersCustomuser', models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'samaira_samairaconversation'


class SamairaSamairamessage(models.Model):
    id = models.BigAutoField(primary_key=True)
    role = models.CharField(max_length=10)
    content = models.TextField()
    created_at = models.DateTimeField()
    conversation = models.ForeignKey(SamairaSamairaconversation, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'samaira_samairamessage'


class SdkInitializationState(models.Model):
    id = models.BigAutoField(primary_key=True)
    key = models.CharField(unique=True, max_length=128)
    completed_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'sdk_initialization_state'


class SipPurchases(models.Model):
    id = models.BigAutoField(primary_key=True)
    fund_isin = models.CharField(max_length=64)
    amount = models.FloatField()
    investment_id = models.CharField(max_length=255)
    payment_id = models.CharField(max_length=255)
    investment_date = models.IntegerField()
    number_of_instalments = models.IntegerField()
    frequency = models.CharField(max_length=16)
    status = models.CharField(max_length=16)
    current_nav = models.FloatField()
    created_at = models.DateField()
    updated_at = models.DateField()
    bank = models.ForeignKey('UserBank', models.DO_NOTHING)
    folio = models.ForeignKey(FolioTable, models.DO_NOTHING, blank=True, null=True)
    mandate = models.ForeignKey(Mandates, models.DO_NOTHING)
    user = models.ForeignKey(BseUser, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'sip_purchases'


class StpPurchases(models.Model):
    id = models.BigAutoField(primary_key=True)
    transfer_isin = models.CharField(max_length=64)
    amount = models.FloatField()
    instalments = models.IntegerField()
    transfer_date = models.IntegerField()
    status = models.CharField(max_length=16)
    created_at = models.DateField()
    updated_at = models.DateField()
    folio = models.ForeignKey(FolioTable, models.DO_NOTHING)
    user = models.ForeignKey(BseUser, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'stp_purchases'


class SwitchPurchases(models.Model):
    id = models.BigAutoField(primary_key=True)
    transfer_isin = models.CharField(max_length=64)
    amount = models.FloatField()
    status = models.CharField(max_length=16)
    created_at = models.DateField()
    updated_at = models.DateField()
    folio = models.ForeignKey(FolioTable, models.DO_NOTHING)
    user = models.ForeignKey(BseUser, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'switch_purchases'


class SwpPurchases(models.Model):
    id = models.BigAutoField(primary_key=True)
    amount = models.FloatField()
    instalments = models.IntegerField()
    transfer_date = models.IntegerField()
    status = models.CharField(max_length=16)
    created_at = models.DateField()
    updated_at = models.DateField()
    folio = models.ForeignKey(FolioTable, models.DO_NOTHING)
    user = models.ForeignKey(BseUser, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'swp_purchases'


class TokenBlacklistBlacklistedtoken(models.Model):
    id = models.BigAutoField(primary_key=True)
    blacklisted_at = models.DateTimeField()
    token = models.OneToOneField('TokenBlacklistOutstandingtoken', models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'token_blacklist_blacklistedtoken'


class TokenBlacklistOutstandingtoken(models.Model):
    id = models.BigAutoField(primary_key=True)
    token = models.TextField()
    created_at = models.DateTimeField(blank=True, null=True)
    expires_at = models.DateTimeField()
    user = models.ForeignKey('UsersCustomuser', models.DO_NOTHING, blank=True, null=True)
    jti = models.CharField(unique=True, max_length=255)

    class Meta:
        managed = False
        db_table = 'token_blacklist_outstandingtoken'


class UniqueIdentities(models.Model):
    id = models.BigAutoField(primary_key=True)
    purpose = models.CharField(unique=True, max_length=64)
    last_id = models.CharField(max_length=32)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'unique_identities'


class UserAddress(models.Model):
    id = models.BigAutoField(primary_key=True)
    address_type = models.CharField(max_length=32)
    address_line = models.CharField(max_length=512)
    pincode = models.CharField(max_length=32)
    city = models.CharField(max_length=128)
    state = models.CharField(max_length=128)
    country = models.CharField(max_length=128)
    created_at = models.DateField()
    updated_at = models.DateField()
    user = models.ForeignKey(BseUser, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'user_address'


class UserBank(models.Model):
    id = models.BigAutoField(primary_key=True)
    account_type = models.CharField(max_length=32)
    bank_name = models.CharField(max_length=255)
    account_number = models.CharField(max_length=64)
    ifsc_code = models.CharField(max_length=32)
    bank_proof_type = models.CharField(max_length=32)
    bank_proof_base_64 = models.TextField()
    user = models.ForeignKey(BseUser, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'user_bank'


class UserHoldingTransactions(models.Model):
    id = models.BigAutoField(primary_key=True)
    user_id = models.BigIntegerField()
    beneficiary_id = models.UUIDField(blank=True, null=True)
    req_id = models.CharField(max_length=128)
    folio_number = models.CharField(max_length=64)
    scheme_isin = models.CharField(max_length=32)
    scheme_name = models.CharField(max_length=255)
    trxn_date = models.DateField()
    amount = models.FloatField()
    units = models.FloatField()
    sign = models.CharField(max_length=4)
    type_flag = models.CharField(max_length=16)
    description = models.CharField(max_length=255)
    created_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'user_holding_transactions'


class UserHoldingsImport(models.Model):
    id = models.BigAutoField(primary_key=True)
    scheme_name = models.CharField(max_length=255)
    scheme_isin = models.CharField(max_length=32)
    market_value = models.FloatField()
    user = models.ForeignKey('UsersCustomuser', models.DO_NOTHING)
    folio_number = models.CharField(max_length=64)
    beneficiary_id = models.UUIDField(blank=True, null=True)
    goal_id = models.BigIntegerField(blank=True, null=True)
    created_at = models.DateTimeField()
    invested_value = models.FloatField()
    units = models.FloatField(blank=True, null=True)
    nav = models.FloatField(blank=True, null=True)
    nav_date = models.DateField(blank=True, null=True)
    asset_type = models.CharField(max_length=32)

    class Meta:
        managed = False
        db_table = 'user_holdings_import'


class UserNominees(models.Model):
    id = models.BigAutoField(primary_key=True)
    nominee_name = models.CharField(max_length=255)
    nominee_relation = models.CharField(max_length=128)
    nominee_dob = models.CharField(max_length=10)
    allocation = models.IntegerField()
    guardian_name = models.CharField(max_length=255)
    guardian_pan = models.CharField(max_length=32)
    user = models.ForeignKey(BseUser, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'user_nominees'


class UsersCustomuser(models.Model):
    id = models.BigAutoField(primary_key=True)
    password = models.CharField(max_length=128)
    is_superuser = models.BooleanField()
    full_name = models.CharField(max_length=1024, blank=True, null=True)
    phone_number = models.CharField(unique=True, max_length=20)
    email = models.CharField(max_length=254, blank=True, null=True)
    dob = models.DateField(blank=True, null=True)
    gender = models.CharField(max_length=10, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    same_as_aadhaar_address = models.BooleanField()
    profile_image = models.CharField(max_length=1024, blank=True, null=True)
    address_line1 = models.CharField(max_length=255, blank=True, null=True)
    address_line2 = models.CharField(max_length=255, blank=True, null=True)
    landmark = models.CharField(max_length=255, blank=True, null=True)
    pincode = models.CharField(max_length=10, blank=True, null=True)
    city = models.CharField(max_length=100, blank=True, null=True)
    state = models.CharField(max_length=100, blank=True, null=True)
    aadhaar_number = models.CharField(max_length=12, blank=True, null=True)
    pan_number = models.CharField(max_length=10, blank=True, null=True)
    fixerra_user_id = models.CharField(max_length=120, blank=True, null=True)
    fixerra_partner_id = models.CharField(max_length=120, blank=True, null=True)
    fixerra_referral_link = models.TextField(blank=True, null=True)
    kyc_status = models.CharField(max_length=20)
    kyc_id = models.CharField(max_length=100, blank=True, null=True)
    is_phone_verified = models.BooleanField()
    is_email_verified = models.BooleanField()
    is_active = models.BooleanField()
    is_staff = models.BooleanField()
    date_joined = models.DateTimeField()
    last_login = models.DateTimeField(blank=True, null=True)
    fixerra_nominee_added = models.BooleanField()
    vantage_client_id = models.CharField(max_length=36, blank=True, null=True)
    vantage_last_synced_at = models.DateTimeField(blank=True, null=True)
    account_source = models.CharField(max_length=20)
    updated_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'users_customuser'


class UsersCustomuserGroups(models.Model):
    id = models.BigAutoField(primary_key=True)
    customuser = models.ForeignKey(UsersCustomuser, models.DO_NOTHING)
    group = models.ForeignKey(AuthGroup, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'users_customuser_groups'
        unique_together = (('customuser', 'group'),)


class UsersCustomuserUserPermissions(models.Model):
    id = models.BigAutoField(primary_key=True)
    customuser = models.ForeignKey(UsersCustomuser, models.DO_NOTHING)
    permission = models.ForeignKey(AuthPermission, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'users_customuser_user_permissions'
        unique_together = (('customuser', 'permission'),)


class UsersEmailotp(models.Model):
    id = models.BigAutoField(primary_key=True)
    email = models.CharField(max_length=254, blank=True, null=True)
    otp = models.CharField(max_length=6, blank=True, null=True)
    is_verified = models.BooleanField()
    expires_at = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'users_emailotp'


class UsersEnablexotp(models.Model):
    id = models.BigAutoField(primary_key=True)
    phone_number = models.CharField(max_length=20)
    otp = models.CharField(max_length=10)
    message_id = models.CharField(max_length=100, blank=True, null=True)
    status = models.CharField(max_length=10)
    created_at = models.DateTimeField()
    expires_at = models.DateTimeField()
    verified_at = models.DateTimeField(blank=True, null=True)
    is_verified = models.BooleanField()

    class Meta:
        managed = False
        db_table = 'users_enablexotp'


class UsersFamilymember(models.Model):
    id = models.UUIDField(primary_key=True)
    member_type = models.CharField(max_length=10)
    relationship = models.CharField(max_length=20, blank=True, null=True)
    full_name = models.CharField(max_length=1024, blank=True, null=True)
    dob = models.DateField(blank=True, null=True)
    gender = models.CharField(max_length=10, blank=True, null=True)
    profile_image = models.CharField(max_length=1024, blank=True, null=True)
    email = models.CharField(max_length=254, blank=True, null=True)
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    address_line1 = models.CharField(max_length=255, blank=True, null=True)
    address_line2 = models.CharField(max_length=255, blank=True, null=True)
    landmark = models.CharField(max_length=255, blank=True, null=True)
    pincode = models.CharField(max_length=10, blank=True, null=True)
    city = models.CharField(max_length=100, blank=True, null=True)
    state = models.CharField(max_length=100, blank=True, null=True)
    same_as_user_address = models.BooleanField()
    same_as_parent_address = models.BooleanField()
    aadhaar_number = models.CharField(max_length=12, blank=True, null=True)
    pan_number = models.CharField(max_length=10, blank=True, null=True)
    kyc_status = models.CharField(max_length=20)
    kyc_id = models.CharField(max_length=100, blank=True, null=True)
    grade = models.CharField(max_length=50, blank=True, null=True)
    school_name = models.CharField(max_length=526, blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    user = models.ForeignKey(UsersCustomuser, models.DO_NOTHING)
    fixerra_nominee_added = models.BooleanField()
    fixerra_partner_id = models.CharField(max_length=120, blank=True, null=True)
    fixerra_user_id = models.CharField(max_length=120, blank=True, null=True)
    linked_user = models.ForeignKey(UsersCustomuser, models.DO_NOTHING, related_name='usersfamilymember_linked_user_set', blank=True, null=True)
    invited_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'users_familymember'


class UsersGoal(models.Model):
    id = models.BigAutoField(primary_key=True)
    name = models.CharField(max_length=200, blank=True, null=True)
    goal_type = models.CharField(max_length=50, blank=True, null=True)
    investment_type = models.CharField(max_length=20, blank=True, null=True)
    target_amount = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True)
    current_value = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True)
    monthly_contribution = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True)
    target_year = models.IntegerField(blank=True, null=True)
    status = models.CharField(max_length=20)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    beneficiary = models.ForeignKey(UsersFamilymember, models.DO_NOTHING, blank=True, null=True)
    user = models.ForeignKey(UsersCustomuser, models.DO_NOTHING)
    expected_monthly_contribution = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True)
    expected_target_amount = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True)
    current_value_synced_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'users_goal'


class UsersMldcallrequest(models.Model):
    id = models.BigAutoField(primary_key=True)
    name = models.CharField(max_length=255)
    email = models.CharField(max_length=254)
    phone = models.CharField(max_length=20)
    allocation_horizon = models.CharField(max_length=20)
    status = models.CharField(max_length=20)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    user = models.ForeignKey(UsersCustomuser, models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'users_mldcallrequest'


class UsersMutualfundscallrequest(models.Model):
    id = models.BigAutoField(primary_key=True)
    name = models.CharField(max_length=255)
    age = models.SmallIntegerField(blank=True, null=True)
    email = models.CharField(max_length=254)
    phone = models.CharField(max_length=20)
    profession = models.CharField(max_length=100)
    status = models.CharField(max_length=20)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    user = models.ForeignKey(UsersCustomuser, models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'users_mutualfundscallrequest'


class UsersMutualfundsenquiry(models.Model):
    id = models.BigAutoField(primary_key=True)
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    email = models.CharField(max_length=254)
    phone = models.CharField(max_length=20)
    subject = models.CharField(max_length=255)
    message = models.TextField()
    status = models.CharField(max_length=20)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'users_mutualfundsenquiry'


class UsersPopupenquiry(models.Model):
    id = models.BigAutoField(primary_key=True)
    page_type = models.CharField(max_length=30)
    name = models.CharField(max_length=255)
    email = models.CharField(max_length=254)
    phone = models.CharField(max_length=20)
    subject = models.CharField(max_length=255)
    message = models.TextField()
    status = models.CharField(max_length=20)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'users_popupenquiry'


class UsersPortfolioreviewrequest(models.Model):
    id = models.BigAutoField(primary_key=True)
    name = models.CharField(max_length=255)
    email = models.CharField(max_length=254)
    phone = models.CharField(max_length=20)
    status = models.CharField(max_length=20)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    pdf_report = models.CharField(max_length=1024, blank=True, null=True)
    user = models.ForeignKey(UsersCustomuser, models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'users_portfolioreviewrequest'


class UsersRiskassessment(models.Model):
    id = models.BigAutoField(primary_key=True)
    name = models.CharField(max_length=255)
    email = models.CharField(max_length=254)
    phone = models.CharField(max_length=20)
    answers = models.JSONField()
    total_score = models.SmallIntegerField()
    risk_category = models.CharField(max_length=30)
    equity_allocation_max = models.SmallIntegerField()
    status = models.CharField(max_length=20)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    user = models.ForeignKey(UsersCustomuser, models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'users_riskassessment'


class VendorAccessTokens(models.Model):
    cache_key = models.CharField(primary_key=True, max_length=255)
    token = models.TextField()
    expires_at = models.FloatField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'vendor_access_tokens'
