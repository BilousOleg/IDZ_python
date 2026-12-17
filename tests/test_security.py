import pytest
from security_utils import validate_password

def test_valid_password():
  assert validate_password("Super_User_2026") == True

def test_short_password():
  assert validate_password("Abc123") == False

def test_password_without_digits():
  assert validate_password("SuperPassword") == False

def test_password_with_admin():
  assert validate_password("Admin12345") == False

def test_password_with_admin_inside():
  assert validate_password("root_admin_pass") == False
  