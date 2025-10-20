class CaesarPermutationCipher:
    def __init__(self):
        self.standard_alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
        self.alphabet_size = 26
        
    def validate_shift_key(self, key):
        if not isinstance(key, int) or key < 1 or key > 25:
            print(f"Error: Shift key must be a number between 1 and 25")
            print(f"You entered: {key}")
            return False
        return True
    
    def validate_keyword(self, keyword):
        if not keyword or not isinstance(keyword, str):
            print("Error: Keyword must be a non-empty string")
            return False
        
        if len(keyword) < 7:
            print(f"Error: Keyword must have at least 7 characters")
            print(f"Current length: {len(keyword)}")
            return False
        
        for char in keyword:
            if not char.isalpha():
                print(f"Error: Keyword can only contain letters")
                print(f"Invalid character found: '{char}'")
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
    
    def create_permuted_alphabet(self, keyword):
        keyword = keyword.upper()
        permuted = ''
        seen = set()
        
        for char in keyword:
            if char not in seen and char in self.standard_alphabet:
                permuted += char
                seen.add(char)
        
        for char in self.standard_alphabet:
            if char not in seen:
                permuted += char
        
        return permuted
    
    def encrypt(self, plaintext, shift_key, keyword):
        if not self.validate_shift_key(shift_key):
            return None
        if not self.validate_keyword(keyword):
            return None
        if not self.validate_text(plaintext):
            return None
        
        plaintext = self.prepare_text(plaintext)
        permuted_alphabet = self.create_permuted_alphabet(keyword)
        ciphertext = ''
        
        print(f"\nStandard alphabet:  {self.standard_alphabet}")
        print(f"Permuted alphabet:  {permuted_alphabet}")
        
        for char in plaintext:
            position = self.standard_alphabet.index(char)
            new_position = (position + shift_key) % self.alphabet_size
            ciphertext += permuted_alphabet[new_position]
        
        return ciphertext
    
    def decrypt(self, ciphertext, shift_key, keyword):
        if not self.validate_shift_key(shift_key):
            return None
        if not self.validate_keyword(keyword):
            return None
        if not self.validate_text(ciphertext):
            return None
        
        ciphertext = self.prepare_text(ciphertext)
        permuted_alphabet = self.create_permuted_alphabet(keyword)
        plaintext = ''
        
        print(f"\nStandard alphabet:  {self.standard_alphabet}")
        print(f"Permuted alphabet:  {permuted_alphabet}")
        
        for char in ciphertext:
            position = permuted_alphabet.index(char)
            original_position = (position - shift_key) % self.alphabet_size
            plaintext += self.standard_alphabet[original_position]
        
        return plaintext