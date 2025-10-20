

class CaesarCipher:
    def __init__(self):
        self.alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
        self.alphabet_size = 26
        
    def validate_key(self, key):
        if not isinstance(key, int) or key < 1 or key > 25:
            print(f"Error: Key must be a number between 1 and 25")
            print(f"You entered: {key}")
            return False
        return True
    
    def validate_text(self, text):
        for char in text:
            if not char.isalpha() and char != ' ':
                print(f"Error: Text can only contain letters (A-Z, a-z) and spaces")
                print(f"Invalid character found: '{char}'")
                return False
        return True
    
    def prepare_text(self, text):
        return text.upper().replace(' ', '')
    
    def encrypt(self, plaintext, key):
        if not self.validate_key(key) or not self.validate_text(plaintext):
            return None
        
        plaintext = self.prepare_text(plaintext)
        ciphertext = ''
        
        for char in plaintext:
            position = self.alphabet.index(char)
            new_position = (position + key) % self.alphabet_size
            ciphertext += self.alphabet[new_position]
        
        return ciphertext
    
    def decrypt(self, ciphertext, key):
        if not self.validate_key(key) or not self.validate_text(ciphertext):
            return None
        
        ciphertext = self.prepare_text(ciphertext)
        plaintext = ''
        
        for char in ciphertext:
            position = self.alphabet.index(char)
            new_position = (position - key) % self.alphabet_size
            plaintext += self.alphabet[new_position]
        
        return plaintext
    
    def brute_force(self, ciphertext):
        if not self.validate_text(ciphertext):
            return None
        
        ciphertext = self.prepare_text(ciphertext)
        print("\nTrying all possible keys:")
        print("-" * 50)
        
        results = []
        for key in range(1, 26):
            decrypted = self.decrypt(ciphertext, key)
            results.append((key, decrypted))
            print(f"Key {key:2d}: {decrypted}")
        
        return results