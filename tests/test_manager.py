import pytest
import os
import tempfile
import json
from src.password_manager import PasswordManager, Password

def test_password_to_dict():
    """Test Password.to_dict method"""
    pwd = Password("gmail", "user@test.com", "secret123")
    data = pwd.to_dict()
    
    assert data['service'] == 'gmail'
    assert data['username'] == 'user@test.com'
    assert data['password'] == 'secret123'
    assert 'created_at' in data
    assert 'updated_at' in data

def test_password_from_dict():
    """TODO: Test Password.from_dict method
    
    Create a dictionary with password data,
    use from_dict to create a Password object,
    assert all fields are correct.
    """
    data = {
        'service': 'github',
        'username': 'dev@test.com',
        'password': 'ghp_token123',
        'created_at': '2024-01-01T10:00:00',
        'updated_at': '2024-01-01T10:00:00'
    }
    # TODO: Create Password using from_dict
    # TODO: Assert all fields match
    pass

def test_add_password():
    """Test adding a password"""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        temp_file = f.name
    
    try:
        manager = PasswordManager(temp_file)
        pwd = manager.add_password("github", "developer", "pass123")
        
        assert pwd.service == "github"
        assert pwd.username == "developer"
        assert len(manager.passwords) == 1
        
        # Check file was created
        assert os.path.exists(temp_file)
        
        # Check duplicate prevention
        with pytest.raises(ValueError):
            manager.add_password("github", "developer", "newpass")
    finally:
        os.unlink(temp_file)

def test_get_password():
    """TODO: Test getting passwords
    
    1. Create manager with temp file
    2. Add 2-3 passwords
    3. Test getting by service
    4. Test getting by service + username
    5. Test case-insensitive search
    """
    pass

def test_list_all_services():
    """TODO: Test listing services
    
    1. Add passwords for different services
    2. Add multiple passwords for same service
    3. Check list returns unique, sorted services
    """
    pass

# Run tests with: uv run pytest tests/