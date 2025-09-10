import pytest
import os
import tempfile
import json
from src.password_manager import PasswordManager, Password


def test_password_to_dict():
    """Test Password.to_dict method"""
    pwd = Password("gmail", "user@test.com", "secret123")
    data = pwd.to_dict()

    assert data["service"] == "gmail"
    assert data["username"] == "user@test.com"
    assert data["password"] == "secret123"
    assert "created_at" in data
    assert "updated_at" in data


def test_password_from_dict():
    """ Test Password.from_dict method

    Create a dictionary with password data,
    use from_dict to create a Password object,
    assert all fields are correct.
    """
    data = {
        "service": "github",
        "username": "dev@test.com",
        "password": "ghp_token123",
        "created_at": "2024-01-01T10:00:00",
        "updated_at": "2024-01-01T10:00:00",
    }
    # Create an instance from Paswword using data dictionary
    pwd = Password.from_dict(data)

    # Assert all fields
    assert pwd.service == data["service"]
    assert pwd.username == data["username"]
    assert pwd.password == data["password"]
    assert pwd.created_at == data["created_at"]
    assert pwd.updated_at == data["updated_at"]


def test_add_password():
    """Test adding a password"""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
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
    """Test getting passwords

    1. Create manager with temp file
    2. Add 2-3 passwords
    3. Test getting by service
    4. Test getting by service + username
    5. Test case-insensitive search
    """
    with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
        temp_file = f.name        
    manager = PasswordManager(temp_file)
    
    p1 = manager.add_password("github", "developer", "pass123")
    p2 = manager.add_password("GitHub", "dev2", "pass456") 
    p3 = manager.add_password("gmail",  "user",   "gpass")

    #Should return 2 passwords object, (all infos of p1,p2)
    pwd = manager.get_password("GITHUB")
    assert len(pwd) == 2
    assert {p.username for p in pwd} == {"developer", "dev2"}
    #Should return 1 password object
    pwd = manager.get_password("GMail")
    assert len(pwd) == 1
    assert pwd[0].username == p3.username
    #Should return one of the githubs services password which user specified
    pwd = manager.get_password("github","developer")
    assert len(pwd) == 1
    assert pwd[0].password == p1.password





def test_list_all_services():
    """Test listing services

    1. Add passwords for different services
    2. Add multiple passwords for same service
    3. Check list returns unique, sorted services
    """

    with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
        temp_file = f.name        
    manager = PasswordManager(temp_file)
    
    p1 = manager.add_password("github", "developer", "pass123")
    p2 = manager.add_password("GitHub", "dev2", "pass456") 
    p3 = manager.add_password("gmail",  "user",   "gpass")

    services = manager.list_all_services()
    assert len(services) == 2 #Check unique value
    assert 'Gmail' in services
    assert 'Github' in services
    assert sorted(list(set([p1.service.title(), p2.service.title(), p3.service.title()]))) == services #Ensure return sorted
# Run tests with: uv run pytest tests/
