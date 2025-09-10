import json
import os
from datetime import datetime
from typing import Dict, List, Optional

class Password:
    """Class to represent a password entry"""
    
    def __init__(self, service: str, username: str, password: str):
        self.service = service
        self.username = username
        self.password = password
        self.created_at = datetime.now().isoformat()
        self.updated_at = datetime.now().isoformat()
    
    def to_dict(self) -> Dict:
        """Convert password to dictionary"""
        return {
            'service': self.service,
            'username': self.username,
            'password': self.password,
            'created_at': self.created_at,
            'updated_at': self.updated_at
        }
    
    @classmethod
    def from_dict(cls, data: Dict):
        """Create Password from dictionary
        
        Hint: Create a new Password instance using data['service'], 
        data['username'], and data['password'].
        Don't forget to set created_at and updated_at from the data!
        """
        # Create a new Password instance using values from the dictionary
        instance = cls(data['service'], data['username'], data['password'])

        # Override the created_at timestamp with the value from the dictionary
        instance.created_at = data["created_at"]

        # Override the updated_at timestamp with the value from the dictionary
        instance.updated_at = data["updated_at"]

        return instance

class PasswordManager:
    """Main password manager class"""
    
    def __init__(self, storage_file: str = "data/passwords.json"):
        self.storage_file = storage_file
        self.passwords: List[Password] = []
        self.load_passwords()
    
    def load_passwords(self):
        """Load passwords from file"""
        if os.path.exists(self.storage_file):
            try:
                with open(self.storage_file, 'r') as f:
                    data = json.load(f)
                    self.passwords = [Password.from_dict(p) for p in data]
            except (json.JSONDecodeError, KeyError) as e:
                print(f"Warning: Could not load passwords file: {e}")
                self.passwords = []
        else:
            self.passwords = []
    
    def save_passwords(self):
        """Save passwords to file
        
        Steps:
        1. Create directory if it doesn't exist (os.makedirs)
        2. Convert self.passwords to list of dictionaries
        3. Save as JSON with nice formatting (indent=2)
        """
        parent_dir = os.path.abspath('.')
        directory = "data"
        path = os.path.join(parent_dir, directory)
        os.makedirs(path, exist_ok=True)
        passwords_list = [p.to_dict() for p in self.passwords]
        # passwords_list = []
        # for p in self.passwords.values():
        #     passwords_list.append(p.to_dict())
        # f"{path}/passwords.json"
        with open("data/passwords.json", "w") as f:
            json.dump(passwords_list,f, indent=2)


    def add_password(self, service: str, username: str, password: str) -> Password:
        """Add a new password"""
        # Check if already exists
        for pwd in self.passwords:
            if pwd.service.lower() == service.lower() and pwd.username == username:
                raise ValueError(f"Password for {service}/{username} already exists")
        
        new_password = Password(service, username, password)
        self.passwords.append(new_password)
        self.save_passwords()
        return new_password
    
    def get_password(self, service: str, username: Optional[str] = None) -> List[Password]:
        """Get password(s) for a service
        
        Args:
            service: Name of the service to search for
            username: Optional username to filter by
            
        Returns:
            List of matching Password objects
            
        Hint: Make the service search case-insensitive!
        """
        results = []
        #Loop through self.passwords
        for p in self.passwords:
            if p.service.lower() == service.lower():
                if username is None or p.username == username:
                    results.append(p)
        #Check if service matches (case-insensitive)

        #If username provided, also check username
        #Add matching passwords to results
        return results
    
    def update_password(self, service: str, username: str, new_password: str) -> Password:
        """ Update an existing password
        
        Find the password matching service and username,
        update its password and updated_at timestamp,
        save to file, and return the updated Password.
        
        Raise ValueError if not found.
        """
        for p in self.passwords:
            if p.service.lower()==service.lower() and p.username == username:
                p.password = new_password
                p.updated_at = datetime.now().isoformat()
                self.save_passwords()
                return p
        raise ValueError(f"Password for service {service}/{username} not found.")
    

    
    def delete_password(self, service: str, username: str) -> bool:
        """Delete a password"""
        for i, pwd in enumerate(self.passwords):
            if pwd.service.lower() == service.lower() and pwd.username == username:
                del self.passwords[i]
                self.save_passwords()
                return True
        return False
    
    def list_all_services(self) -> List[str]:
        """ List all unique services
        
        Return a sorted list of all unique service names.
        Hint: Use a set to get unique values, then sort!
        """
        all_services = {p.service.title() for p in self.passwords}
        return sorted(list(set(all_services)))