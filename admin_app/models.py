import os

from cryptography.fernet import Fernet
from django.conf import settings
from django.db import models


def _get_fernet() -> Fernet:
    key = getattr(settings, 'ADMIN_ENCRYPTION_KEY', None) or os.environ.get('ADMIN_ENCRYPTION_KEY')
    if not key:
        raise ValueError('ADMIN_ENCRYPTION_KEY is not configured.')
    return Fernet(key.encode())


def encrypt_value(value: str) -> str:
    if value is None:
        return ''
    return _get_fernet().encrypt(value.encode()).decode()


def decrypt_value(value: str) -> str:
    if not value:
        return ''
    return _get_fernet().decrypt(value.encode()).decode()


def generate_octaraa_id(admin_id: int | None = None) -> str:
    if admin_id is None:
        return 'octaraa-admin-001'
    return f'octaraa-admin-{admin_id:03d}'


class AdminTable(models.Model):
    id = models.BigAutoField(primary_key=True)
    octaraa_id = models.CharField(max_length=50, unique=True, editable=False, blank=True)
    email_id = models.EmailField(max_length=255, unique=True)
    mobile_number = models.CharField(max_length=20)
    password = models.TextField()
    full_name = models.CharField(max_length=255)
    added_by = models.CharField(max_length=255, default='SYSTEM')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'admin_table'
        ordering = ['-created_at']

    def set_password(self, raw_password: str) -> None:
        self.password = encrypt_value(raw_password)

    def get_password(self) -> str:
        return decrypt_value(self.password)

    def verify_password(self, raw_password: str) -> bool:
        if not self.password:
            return False
        try:
            return decrypt_value(self.password) == raw_password
        except Exception:
            return False

    def save(self, *args, **kwargs):
        if self.password and not self.password.startswith('gAAAA'):
            self.password = encrypt_value(self.password)

        if not self.pk:
            super().save(*args, **kwargs)
            if not self.octaraa_id:
                self.octaraa_id = generate_octaraa_id(self.id)
                super().save(update_fields=['octaraa_id'])
            return

        if not self.octaraa_id or not self.octaraa_id.startswith('octaraa-admin-'):
            self.octaraa_id = generate_octaraa_id(self.id)

        super().save(*args, **kwargs)

    def __str__(self):
        return self.full_name or self.email_id


class AdminOTP(models.Model):
    email_id = models.EmailField(max_length=255)
    otp = models.CharField(max_length=10, default='111111')
    is_verified = models.BooleanField(default=False)
    is_used = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    used_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = 'admin_otp'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.email_id} - {self.otp}'
