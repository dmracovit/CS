

class VigenereCipher:
    ROMANIAN_ALPHABET = 'AĂÂBCDEFGHIÎJKLMNOPQRSȘTȚUVWXYZ'
    
    def __init__(self):
        self.char_to_num = {char: idx for idx, char in enumerate(self.ROMANIAN_ALPHABET)}
        self.num_to_char = {idx: char for idx, char in enumerate(self.ROMANIAN_ALPHABET)}
        self.alphabet_size = len(self.ROMANIAN_ALPHABET)
    
    def preprocess_text(self, text):
        """
        Remove spaces and convert to uppercase
        """
        text = text.replace(' ', '')
        text = text.upper()
        return text
    
    def validate_text(self, text):
        """
        Validate that all characters are in the Romanian alphabet
        Returns (is_valid, error_message)
        """
        for char in text:
            if char not in self.char_to_num:
                return False, f"Caracter invalid: '{char}'. Utilizați doar literele: {self.ROMANIAN_ALPHABET}"
        return True, ""
    
    def validate_key(self, key):
        """
        Validate key: length >= 7 and all characters valid
        Returns (is_valid, error_message)
        """
        if len(key) < 7:
            return False, "Lungimea cheii trebuie să fie cel puțin 7 caractere!"
        
        is_valid, error_msg = self.validate_text(key)
        if not is_valid:
            return False, error_msg
        
        return True, ""
    
    def encrypt(self, plaintext, key):
        """
        Encrypt plaintext using Vigenere cipher
        Formula: C = (P + K) mod 31
        """
        plaintext = self.preprocess_text(plaintext)
        key = self.preprocess_text(key)
        
        is_valid, error_msg = self.validate_text(plaintext)
        if not is_valid:
            raise ValueError(error_msg)
        
        is_valid, error_msg = self.validate_key(key)
        if not is_valid:
            raise ValueError(error_msg)
        
        ciphertext = []
        key_length = len(key)
        
        for i, char in enumerate(plaintext):
            p = self.char_to_num[char]
            k = self.char_to_num[key[i % key_length]]
            
            c = (p + k) % self.alphabet_size
            
            ciphertext.append(self.num_to_char[c])
        
        return ''.join(ciphertext)
    
    def decrypt(self, ciphertext, key):
        """
        Decrypt ciphertext using Vigenere cipher
        Formula: P = (C - K) mod 31
        """
        ciphertext = self.preprocess_text(ciphertext)
        key = self.preprocess_text(key)
        
        is_valid, error_msg = self.validate_text(ciphertext)
        if not is_valid:
            raise ValueError(error_msg)
        
        is_valid, error_msg = self.validate_key(key)
        if not is_valid:
            raise ValueError(error_msg)
        
        plaintext = []
        key_length = len(key)
        
        for i, char in enumerate(ciphertext):
            c = self.char_to_num[char]
            k = self.char_to_num[key[i % key_length]]
            
            p = (c - k) % self.alphabet_size
            
            plaintext.append(self.num_to_char[p])
        
        return ''.join(plaintext)
