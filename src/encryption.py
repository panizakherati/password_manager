import base64

class SimpleEncryption:
    """
    Simple XOR encryption for learning purposes.
    ⚠️ NOT SECURE - Don't use for real passwords!
    """
    
    def __init__(self, key: str = "mysecretkey"):
        self.key = key
    
    def encrypt(self, text: str) -> str:
        """TODO: Encrypt text using XOR
        
        Steps:
        1. Create empty list for encrypted bytes
        2. For each character in text:
           - Get its ASCII value (ord)
           - XOR with corresponding key character
           - Use modulo to cycle through key
        3. Convert to bytes and encode as base64
        
        Example:
        text[i] XOR key[i % len(key)]
        """
        encrypted = []
        for i, char in enumerate(text):
            # TODO: XOR character with key character
            # key_char = self.key[i % len(self.key)]
            # encrypted_char = ord(char) ^ ord(key_char)
            # encrypted.append(encrypted_char)
            pass
        
        # TODO: Convert to base64
        # return base64.b64encode(bytes(encrypted)).decode('utf-8')
        return text  # Remove this line
    
    def decrypt(self, encrypted: str) -> str:
        """TODO: Decrypt text
        
        XOR encryption is symmetric, so decryption is the same process!
        1. Decode from base64
        2. XOR each byte with key
        3. Convert back to string
        """
        pass  # Remove this and implement