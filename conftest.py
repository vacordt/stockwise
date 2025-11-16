"""
Pytest configuration and hooks for test case ID visibility
Includes Django setup and fixtures
"""
import os
import pytest
import django
from django.conf import settings
from django.test import Client
from decimal import Decimal
from passlib.hash import bcrypt

# Configure Django settings before any imports
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'stockwise_py.settings')
django.setup()

from core.models import Product, AppUser, Sale, StockAddition, SMS


@pytest.fixture
def client():
    """Basic Django test client"""
    return Client()


@pytest.fixture
def admin_client():
    """Django test client with admin user"""
    from django.test import Client
    from core.models import AppUser
    
    client = Client()
    
    # Helper to safely hash password
    def safe_hash(pwd):
        try:
            pwd_clean = pwd[:72] if len(pwd) > 72 else pwd
            return bcrypt.hash(pwd_clean)
        except Exception:
            import hashlib
            return hashlib.md5(pwd.encode()).hexdigest()
    
    # Create admin user
    admin_user = AppUser.objects.create(
        username='admin',
        password=safe_hash('admin123'),
        phone_number='1234567890',
        role='Admin'
    )
    
    # Mock authentication by setting session
    session = client.session
    session['user_id'] = admin_user.user_id
    session['app_role'] = 'admin'
    session.save()
    
    return client, admin_user


@pytest.fixture
def sample_product():
    """Create a sample product for testing"""
    return Product.objects.create(
        name='Test Product',
        price=Decimal('50.00'),
        cost=Decimal('30.00'),
        stock=100,
        size='120'
    )


@pytest.fixture
def sample_user():
    """Create a sample user for testing"""
    def safe_hash(pwd):
        try:
            pwd_clean = pwd[:72] if len(pwd) > 72 else pwd
            return bcrypt.hash(pwd_clean)
        except Exception:
            import hashlib
            return hashlib.md5(pwd.encode()).hexdigest()
    
    return AppUser.objects.create(
        username='testuser',
        password=safe_hash('testpass'),
        phone_number='9876543210',
        role='Secretary'
    )


@pytest.hookimpl(tryfirst=True)
def pytest_runtest_setup(item):
    """Display test case ID when test starts"""
    testcase_marker = item.get_closest_marker('testcase')
    if testcase_marker and testcase_marker.args:
        testcase_id = testcase_marker.args[0]
        print(f"\n[{testcase_id}] Running: {item.name}", flush=True)
