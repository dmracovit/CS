"""
Lucrare de laborator 3.2 - Cifrul Vigenere pentru limba română
Acest program permite criptarea și decriptarea mesajelor folosind cifrul Vigenere
cu alfabetul românesc (31 de litere).
"""

from vigenere_cipher import VigenereCipher

def print_menu():
    """Display the main menu"""
    print("\n" + "="*60)
    print("        CIFRUL VIGENERE - LIMBA ROMÂNĂ (31 litere)")
    print("="*60)
    print("Alfabetul românesc: A Ă Â B C D E F G H I Î J K L M N O P Q R S Ș T Ț U V W X Y Z")
    print("\nOpțiuni:")
    print("  1. Criptare")
    print("  2. Decriptare")
    print("  3. Informații despre algoritm")
    print("  0. Ieșire")
    print("="*60)

def print_algorithm_info():
    """Display information about the Vigenere cipher algorithm"""
    print("\n" + "-"*60)
    print("INFORMAȚII DESPRE CIFRUL VIGENERE")
    print("-"*60)
    print("Cifrul Vigenere este un cifru de substituție polialfabetică.")
    print("\nAlfabetul românesc folosit: 31 de litere")
    print("  A Ă Â B C D E F G H I Î J K L M N O P Q R S Ș T Ț U V W X Y Z")
    print("  0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30")
    print("\nFormule matematice:")
    print("  Criptare: C = (P + K) mod 31")
    print("  Decriptare: P = (C - K) mod 31")
    print("\nunde:")
    print("  P = valoarea numerică a literei din textul clar")
    print("  K = valoarea numerică a literei din cheie")
    print("  C = valoarea numerică a literei din criptogramă")
    print("\nReguli:")
    print("  - Lungimea cheii: minimum 7 caractere")
    print("  - Spațiile sunt eliminate automat")
    print("  - Literele sunt convertite automat în majuscule")
    print("  - Cheia se repetă pentru a acoperi întregul mesaj")
    print("-"*60)

def get_valid_input(prompt, input_type="text"):
    """Get and validate user input"""
    while True:
        user_input = input(prompt).strip()
        if not user_input:
            print("Eroare: Introduceți o valoare!")
            continue
        return user_input

def main():
    """Main program loop"""
    cipher = VigenereCipher()
    
    while True:
        print_menu()
        choice = input("\nAlegeți opțiunea (0-3): ").strip()
        
        if choice == '0':
            print("\nLa revedere!")
            break
        
        elif choice == '3':
            print_algorithm_info()
            input("\nApăsați Enter pentru a continua...")
            continue
        
        elif choice in ['1', '2']:
            operation = "Criptare" if choice == '1' else "Decriptare"
            print(f"\n--- {operation.upper()} ---")
            
            while True:
                key = get_valid_input("\nIntroduceți cheia (minimum 7 caractere): ")
                is_valid, error_msg = cipher.validate_key(key)
                if is_valid:
                    break
                print(f"Eroare: {error_msg}")
            
            if choice == '1':
                message = get_valid_input("\nIntroduceți mesajul de criptat: ")
                
                try:
                    print("\n--- PROCESARE ---")
                    print(f"Mesaj original: {message}")
                    print(f"Mesaj procesat: {cipher.preprocess_text(message)}")
                    print(f"Cheie: {cipher.preprocess_text(key)}")
                    
                    result = cipher.encrypt(message, key)
                    
                    print("\n--- REZULTAT ---")
                    print(f"Criptogramă: {result}")
                    
                except ValueError as e:
                    print(f"\nEroare: {e}")
            
            else:  
                ciphertext = get_valid_input("\nIntroduceți criptograma de decriptat: ")
                
                try:
                    print("\n--- PROCESARE ---")
                    print(f"Criptogramă: {cipher.preprocess_text(ciphertext)}")
                    print(f"Cheie: {cipher.preprocess_text(key)}")
                    
                    result = cipher.decrypt(ciphertext, key)
                    
                    print("\n--- REZULTAT ---")
                    print(f"Mesaj decriptat: {result}")
                    
                except ValueError as e:
                    print(f"\nEroare: {e}")
            
            input("\nApăsați Enter pentru a continua...")
        
        else:
            print("\nOpțiune invalidă! Alegeți 0, 1, 2 sau 3.")
            input("Apăsați Enter pentru a continua...")

if __name__ == "__main__":
    main()
