"""
Main program for Caesar Cipher
"""

from caesar_cipher import CaesarCipher
from caesar_permutation import CaesarPermutationCipher

def display_menu():
    print("\n" + "="*60)
    print("CAESAR CIPHER - LABORATORY 1")
    print("="*60)
    print("1. Classical Caesar Cipher")
    print("2. Caesar Cipher with Permutation")
    print("3. Brute Force Attack (Classical Caesar only)")
    print("4. Demonstration (Task 1.3)")
    print("0. Exit")
    print("-"*60)

def caesar_classic_menu():
    cipher = CaesarCipher()
    
    while True:
        print("\n" + "-"*40)
        print("CLASSICAL CAESAR CIPHER")
        print("-"*40)
        print("1. Encryption")
        print("2. Decryption")
        print("0. Back")
        
        choice = input("\nChoose option: ")
        
        if choice == '0':
            break
        elif choice == '1':
            text = input("Enter text to encrypt: ")
            try:
                key = int(input("Enter key (1-25): "))
                result = cipher.encrypt(text, key)
                if result:
                    print(f"\nOriginal text: {text}")
                    print(f"Prepared text: {cipher.prepare_text(text)}")
                    print(f"Key: {key}")
                    print(f"Ciphertext: {result}")
            except ValueError:
                print("Error: Key must be an integer!")
                
        elif choice == '2':
            text = input("Enter ciphertext to decrypt: ")
            try:
                key = int(input("Enter key (1-25): "))
                result = cipher.decrypt(text, key)
                if result:
                    print(f"\nCiphertext: {text}")
                    print(f"Key: {key}")
                    print(f"Decrypted text: {result}")
            except ValueError:
                print("Error: Key must be an integer!")

def caesar_permutation_menu():
    cipher = CaesarPermutationCipher()
    
    while True:
        print("\n" + "-"*40)
        print("CAESAR CIPHER WITH PERMUTATION")
        print("-"*40)
        print("1. Encryption")
        print("2. Decryption")
        print("0. Back")
        
        choice = input("\nChoose option: ")
        
        if choice == '0':
            break
        elif choice == '1':
            text = input("Enter text to encrypt: ")
            try:
                shift_key = int(input("Enter shift key k1 (1-25): "))
                keyword = input("Enter keyword k2 (min. 7 characters): ")
                result = cipher.encrypt(text, shift_key, keyword)
                if result:
                    print(f"\nOriginal text: {text}")
                    print(f"Prepared text: {cipher.prepare_text(text)}")
                    print(f"Shift key (k1): {shift_key}")
                    print(f"Keyword (k2): {keyword}")
                    print(f"Ciphertext: {result}")
            except ValueError:
                print("Error: Shift key must be an integer!")
                
        elif choice == '2':
            text = input("Enter ciphertext to decrypt: ")
            try:
                shift_key = int(input("Enter shift key k1 (1-25): "))
                keyword = input("Enter keyword k2 (min. 7 characters): ")
                result = cipher.decrypt(text, shift_key, keyword)
                if result:
                    print(f"\nCiphertext: {text}")
                    print(f"Shift key (k1): {shift_key}")
                    print(f"Keyword (k2): {keyword}")
                    print(f"Decrypted text: {result}")
            except ValueError:
                print("Error: Shift key must be an integer!")

def brute_force_demo():
    cipher = CaesarCipher()
    
    print("\n" + "-"*40)
    print("BRUTE FORCE ATTACK")
    print("-"*40)
    
    print("\nExample from assignment:")
    print("Original message: BRUTE FORCE ATTACK")
    print("Key used: 17")
    
    original = "BRUTE FORCE ATTACK"
    key = 17
    encrypted = cipher.encrypt(original, key)
    print(f"Ciphertext: {encrypted}")
    
    input("\nPress Enter to start brute force attack...")
    cipher.brute_force(encrypted)
    
    print("\n" + "-"*40)
    custom = input("Do you want to test with another ciphertext? (yes/no): ")
    if custom.lower() == 'yes':
        ciphertext = input("Enter ciphertext: ")
        cipher.brute_force(ciphertext)

def task_3_demo():
    cipher = CaesarPermutationCipher()
    
    print("\n" + "="*60)
    print("TASK 1.3 - ENCRYPTED MESSAGE EXCHANGE")
    print("="*60)
    print("\nThis demonstration simulates message exchange between two students.")
    
    print("\n--- STUDENT 1 ---")
    message1 = input("Student 1 - Enter message (7-10 characters, no spaces): ")
    if len(cipher.prepare_text(message1)) < 7 or len(cipher.prepare_text(message1)) > 10:
        print("Warning: Message must have between 7-10 characters!")
        return
    
    try:
        key1_shift = int(input("Student 1 - Shift key k1 (1-25): "))
        key1_word = input("Student 1 - Keyword k2 (min. 7 characters): ")
        
        encrypted1 = cipher.encrypt(message1, key1_shift, key1_word)
        if encrypted1:
            print(f"\nOriginal message: {message1}")
            print(f"Ciphertext: {encrypted1}")
            print(f"Keys transmitted: k1={key1_shift}, k2={key1_word}")
    except ValueError:
        print("Error entering key!")
        return
    
    print("\n--- STUDENT 2 ---")
    message2 = input("Student 2 - Enter message (7-10 characters, no spaces): ")
    if len(cipher.prepare_text(message2)) < 7 or len(cipher.prepare_text(message2)) > 10:
        print("Warning: Message must have between 7-10 characters!")
        return
    
    try:
        key2_shift = int(input("Student 2 - Shift key k1 (1-25): "))
        key2_word = input("Student 2 - Keyword k2 (min. 7 characters): ")
        
        encrypted2 = cipher.encrypt(message2, key2_shift, key2_word)
        if encrypted2:
            print(f"\nOriginal message: {message2}")
            print(f"Ciphertext: {encrypted2}")
            print(f"Keys transmitted: k1={key2_shift}, k2={key2_word}")
    except ValueError:
        print("Error entering key!")
        return
    
    print("\n" + "="*40)
    print("EXCHANGE AND DECRYPTION")
    print("="*40)
    
    print("\n--- Student 1 decrypts Student 2's message ---")
    decrypted2 = cipher.decrypt(encrypted2, key2_shift, key2_word)
    if decrypted2:
        print(f"Received ciphertext: {encrypted2}")
        print(f"Decrypted message: {decrypted2}")
        print(f"Original message: {cipher.prepare_text(message2)}")
        print(f"Verification: {'CORRECT!' if decrypted2 == cipher.prepare_text(message2) else 'INCORRECT!'}")
    
    print("\n--- Student 2 decrypts Student 1's message ---")
    decrypted1 = cipher.decrypt(encrypted1, key1_shift, key1_word)
    if decrypted1:
        print(f"Received ciphertext: {encrypted1}")
        print(f"Decrypted message: {decrypted1}")
        print(f"Original message: {cipher.prepare_text(message1)}")
        print(f"Verification: {'CORRECT!' if decrypted1 == cipher.prepare_text(message1) else 'INCORRECT!'}")

def main():
    """Main function"""
    while True:
        display_menu()
        choice = input("\nChoose option: ")
        
        if choice == '0':
            print("\nGoodbye!")
            break
        elif choice == '1':
            caesar_classic_menu()
        elif choice == '2':
            caesar_permutation_menu()
        elif choice == '3':
            brute_force_demo()
        elif choice == '4':
            task_3_demo()
        else:
            print("Invalid option! Please try again.")

if __name__ == "__main__":
    main()