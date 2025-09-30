import os
import re
import string
import random
from collections import Counter
from datetime import datetime


class CaesarCipher:
    """Enhanced Caesar Cipher with multiple modes and advanced features."""

    def __init__(self):
        self.alphabet = string.ascii_uppercase
        self.history = []

        
        self.english_freq = {
            'E': 12.02, 'T': 9.10, 'A': 8.12, 'O': 7.68, 'I': 6.97,
            'N': 6.75, 'S': 6.33, 'H': 6.09, 'R': 5.99, 'D': 4.25,
            'L': 4.03, 'C': 2.78, 'U': 2.76, 'M': 2.41, 'W': 2.36,
            'F': 2.23, 'G': 2.02, 'Y': 1.97, 'P': 1.93, 'B': 1.29,
            'V': 0.98, 'K': 0.77, 'J': 0.15, 'X': 0.15, 'Q': 0.10, 'Z': 0.07
        }

    def encrypt(self, text, shift, mode='standard'):
        """
        Enhanced encryption with multiple modes.

        Args:
            text (str): Text to encrypt
            shift (int): Shift value or key
            mode (str): Encryption mode - 'standard', 'reverse', 'double'

        Returns:
            str: Encrypted text
        """
        if mode == 'standard':
            return self._caesar_transform(text, shift)
        elif mode == 'reverse':
            
            return self._caesar_transform(text[::-1], shift)
        elif mode == 'double':
            
            first_pass = self._caesar_transform(text, shift)
            return self._caesar_transform(first_pass, shift // 2 + 1)
        else:
            raise ValueError("Invalid mode. Use 'standard', 'reverse', or 'double'")

    def decrypt(self, text, shift, mode='standard'):
        """
        Enhanced decryption with multiple modes.

        Args:
            text (str): Text to decrypt
            shift (int): Shift value or key
            mode (str): Decryption mode - 'standard', 'reverse', 'double'

        Returns:
            str: Decrypted text
        """
        if mode == 'standard':
            return self._caesar_transform(text, -shift)
        elif mode == 'reverse':
            
            decrypted = self._caesar_transform(text, -shift)
            return decrypted[::-1]
        elif mode == 'double':
           
            first_pass = self._caesar_transform(text, -(shift // 2 + 1))
            return self._caesar_transform(first_pass, -shift)
        else:
            raise ValueError("Invalid mode. Use 'standard', 'reverse', or 'double'")

    def _caesar_transform(self, text, shift):
        """Core Caesar cipher transformation."""
        result = ""
        for char in text:
            if char.isalpha():
                ascii_offset = 65 if char.isupper() else 97
                shifted_char = chr((ord(char) - ascii_offset + shift) % 26 + ascii_offset)
                result += shifted_char
            else:
                result += char
        return result

    def brute_force_with_scoring(self, text):
        """
        Advanced brute force with frequency analysis scoring.

        Args:
            text (str): Encrypted text to crack

        Returns:
            list: Sorted list of (shift, decrypted_text, score) tuples
        """
        results = []

        for shift in range(1, 26):
            decrypted = self.decrypt(text, shift)
            score = self._calculate_english_score(decrypted)
            results.append((shift, decrypted, score))

      
        return sorted(results, key=lambda x: x[2], reverse=True)

    def _calculate_english_score(self, text):
        """Calculate how similar text is to English using frequency analysis."""
        text = ''.join(char.upper() for char in text if char.isalpha())
        if not text:
            return 0

        text_freq = Counter(text)
        total_chars = len(text)

        score = 0
        for char in self.alphabet:
            observed_freq = (text_freq.get(char, 0) / total_chars) * 100
            expected_freq = self.english_freq.get(char, 0)
            
            score += max(0, 10 - abs(observed_freq - expected_freq))

        return score

    def generate_random_key(self):
        """Generate a random shift value."""
        return random.randint(1, 25)

    def analyze_text(self, text):
        """
        Perform statistical analysis on text.

        Args:
            text (str): Text to analyze

        Returns:
            dict: Analysis results
        """
        clean_text = ''.join(char.upper() for char in text if char.isalpha())
        if not clean_text:
            return {"error": "No alphabetic characters found"}

        total_chars = len(clean_text)
        char_count = Counter(clean_text)

        analysis = {
            "total_chars": total_chars,
            "unique_chars": len(char_count),
            "most_common": char_count.most_common(5),
            "frequency_distribution": {
                char: (count / total_chars) * 100
                for char, count in char_count.items()
            },
            "english_similarity": self._calculate_english_score(text)
        }

        return analysis

    def save_to_file(self, content, filename=None):
        """Save content to a file."""
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"caesar_output_{timestamp}.txt"

        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(content)
            return filename
        except Exception as e:
            raise Exception(f"Error saving file: {e}")

    def load_from_file(self, filename):
        """Load content from a file."""
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                return f.read()
        except Exception as e:
            raise Exception(f"Error loading file: {e}")

    def add_to_history(self, operation, original, result, shift, mode='standard'):
        """Add operation to history."""
        entry = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "operation": operation,
            "original": original,
            "result": result,
            "shift": shift,
            "mode": mode
        }
        self.history.append(entry)

    def get_history(self, limit=10):
        """Get recent history entries."""
        return self.history[-limit:]

    def clear_history(self):
        """Clear operation history."""
        self.history.clear()


class CaesarCipherUI:
    """Enhanced user interface for Caesar Cipher operations."""

    def __init__(self):
        self.cipher = CaesarCipher()
        self.current_text = ""
        self.current_shift = 3
        self.current_mode = 'standard'

    def display_banner(self):
        """Display program banner."""
        print("\n" + "=" * 70)
        print("                  ENHANCED CAESAR CIPHER SUITE ")
        print("=" * 70)
        print("   Advanced encryption, decryption, and cryptanalysis tools")
        print("-" * 70)

    def display_main_menu(self):
        """Display the main menu."""
        print("\n MAIN MENU:")
        print("1.  Encrypt text")
        print("2.  Decrypt text")
        print("3.  Brute force attack (with AI scoring)")
        print("4.  Text analysis & frequency analysis")
        print("5.  Smart decrypt (auto-detect best result)")
        print("6.  File operations")
        print("7.  Random key generator")
        print("8.  Operation history")
        print("9.  ⚙Settings & modes")
        print("10. Help & examples")
        print("11. Exit")
        print("-" * 50)

    def get_text_input(self, prompt="Enter text"):
        """Get text input with validation."""
        while True:
            text = input(f"\n{prompt}: ").strip()
            if text:
                return text
            print("⚠Text cannot be empty. Please try again.")

    def get_shift_input(self, allow_random=True):
        """Get shift value with validation."""
        while True:
            prompt = "Enter shift value (1-25"
            if allow_random:
                prompt += ", or 'r' for random"
            prompt += "): "

            shift_input = input(prompt).strip().lower()

            if allow_random and shift_input == 'r':
                shift = self.cipher.generate_random_key()
                print(f"🎲 Random shift generated: {shift}")
                return shift

            try:
                shift = int(shift_input)
                if 1 <= shift <= 25:
                    return shift
                else:
                    print("⚠Shift must be between 1 and 25.")
            except ValueError:
                print("⚠Please enter a valid number or 'r' for random.")

    def get_mode_input(self):
        """Get encryption mode."""
        modes = {'1': 'standard', '2': 'reverse', '3': 'double'}
        print("\n Encryption Modes:")
        print("1. Standard Caesar (default)")
        print("2. Reverse Caesar (reverse text first)")
        print("3. Double Caesar (apply cipher twice)")

        while True:
            choice = input("Select mode (1-3, default 1): ").strip() or '1'
            if choice in modes:
                return modes[choice]
            print("⚠Please enter 1, 2, or 3.")

    def encrypt_menu(self):
        """Handle encryption operations."""
        print("\n ENCRYPTION MODE")
        text = self.get_text_input("Enter text to encrypt")
        shift = self.get_shift_input()
        mode = self.get_mode_input()

        try:
            encrypted = self.cipher.encrypt(text, shift, mode)
            self.cipher.add_to_history("encrypt", text, encrypted, shift, mode)

            print(f"\n ENCRYPTION COMPLETE:")
            print(f"Original:  {text}")
            print(f"Mode:      {mode.title()}")
            print(f"Shift:     {shift}")
            print(f"Encrypted: {encrypted}")

            
            save = input("\n Save result to file? (y/n): ").strip().lower()
            if save == 'y':
                content = f"Encryption Results\n{'=' * 20}\nOriginal: {text}\nMode: {mode}\nShift: {shift}\nEncrypted: {encrypted}\n"
                filename = self.cipher.save_to_file(content)
                print(f" Saved to: {filename}")

        except Exception as e:
            print(f" Encryption failed: {e}")

    def decrypt_menu(self):
        """Handle decryption operations."""
        print("\n DECRYPTION MODE")
        text = self.get_text_input("Enter text to decrypt")
        shift = self.get_shift_input(allow_random=False)
        mode = self.get_mode_input()

        try:
            decrypted = self.cipher.decrypt(text, shift, mode)
            self.cipher.add_to_history("decrypt", text, decrypted, shift, mode)

            print(f"\n DECRYPTION COMPLETE:")
            print(f"Encrypted: {text}")
            print(f"Mode:      {mode.title()}")
            print(f"Shift:     {shift}")
            print(f"Decrypted: {decrypted}")

        except Exception as e:
            print(f" Decryption failed: {e}")

    def brute_force_menu(self):
        """Handle brute force attacks with AI scoring."""
        print("\n BRUTE FORCE ATTACK")
        text = self.get_text_input("Enter encrypted text to crack")

        print("\n Analyzing all possible shifts with AI scoring...")
        results = self.cipher.brute_force_with_scoring(text)

        print(f"\n TOP 10 MOST LIKELY RESULTS:")
        print("-" * 80)
        print(f"{'Rank':<4} {'Shift':<5} {'Score':<8} {'Decrypted Text':<50}")
        print("-" * 80)

        for i, (shift, decrypted, score) in enumerate(results[:10], 1):
            print(f"{i:<4} {shift:<5} {score:<8.1f} {decrypted[:47]}...")

        print(f"\n Most likely result (Shift {results[0][0]}): {results[0][1]}")

    def analyze_text_menu(self):
        """Handle text analysis."""
        print("\n TEXT ANALYSIS")
        text = self.get_text_input("Enter text to analyze")

        analysis = self.cipher.analyze_text(text)

        if "error" in analysis:
            print(f" {analysis['error']}")
            return

        print(f"\n ANALYSIS RESULTS:")
        print(f"Total characters: {analysis['total_chars']}")
        print(f"Unique characters: {analysis['unique_chars']}")
        print(f"English similarity score: {analysis['english_similarity']:.1f}")

        print(f"\n Most common letters:")
        for char, count in analysis['most_common']:
            freq = (count / analysis['total_chars']) * 100
            print(f"  {char}: {count} times ({freq:.1f}%)")

    def smart_decrypt_menu(self):
        """Auto-detect best decryption."""
        print("\n SMART DECRYPT")
        text = self.get_text_input("Enter encrypted text")

        print("\n AI is analyzing the text...")
        results = self.cipher.brute_force_with_scoring(text)
        best_shift, best_result, best_score = results[0]

        print(f"\n BEST DECRYPTION FOUND:")
        print(f"Shift: {best_shift}")
        print(f"Confidence Score: {best_score:.1f}")
        print(f"Result: {best_result}")

        self.cipher.add_to_history("smart_decrypt", text, best_result, best_shift)

    def file_operations_menu(self):
        """Handle file operations."""
        print("\n FILE OPERATIONS")
        print("1. Load text from file")
        print("2. Save current result to file")
        print("3. Process file (encrypt/decrypt)")

        choice = input("Select option (1-3): ").strip()

        if choice == '1':
            filename = input("Enter filename: ").strip()
            try:
                content = self.cipher.load_from_file(filename)
                print(f" Loaded {len(content)} characters from {filename}")
                print(f"Preview: {content[:100]}...")
            except Exception as e:
                print(f" {e}")

        elif choice == '3':
            filename = input("Enter input filename: ").strip()
            try:
                content = self.cipher.load_from_file(filename)
                operation = input("Encrypt or decrypt? (e/d): ").strip().lower()
                shift = self.get_shift_input()
                mode = self.get_mode_input()

                if operation == 'e':
                    result = self.cipher.encrypt(content, shift, mode)
                    op_name = "encrypted"
                else:
                    result = self.cipher.decrypt(content, shift, mode)
                    op_name = "decrypted"

                output_filename = self.cipher.save_to_file(result)
                print(f"✅ File {op_name} and saved to: {output_filename}")

            except Exception as e:
                print(f"❌ {e}")

    def history_menu(self):
        """Display operation history."""
        print("\n📈 OPERATION HISTORY")
        history = self.cipher.get_history()

        if not history:
            print("No operations in history yet.")
            return

        for i, entry in enumerate(history, 1):
            print(f"\n{i}. {entry['timestamp']} - {entry['operation'].upper()}")
            print(f"   Mode: {entry['mode']}, Shift: {entry['shift']}")
            print(f"   Original: {entry['original'][:50]}...")
            print(f"   Result:   {entry['result'][:50]}...")

    def help_menu(self):
        """Display help and examples."""
        print("\n❓ HELP & EXAMPLES")
        print("\n🔍 What is Caesar Cipher?")
        print("A substitution cipher where each letter is shifted by a fixed number of positions.")
        print("Example: 'HELLO' with shift 3 becomes 'KHOOR'")

        print("\n🎯 Modes Explained:")
        print("• Standard: Classic Caesar cipher")
        print("• Reverse: Text is reversed before encryption")
        print("• Double: Cipher applied twice for extra security")

        print("\n💡 Tips:")
        print("• Use frequency analysis to crack unknown ciphers")
        print("• Longer texts are easier to crack with brute force")
        print("• Smart decrypt uses AI to find the most English-like result")

    def run(self):
        """Main program loop."""
        self.display_banner()

        while True:
            self.display_main_menu()

            try:
                choice = input("Select option (1-11): ").strip()

                if choice == '1':
                    self.encrypt_menu()
                elif choice == '2':
                    self.decrypt_menu()
                elif choice == '3':
                    self.brute_force_menu()
                elif choice == '4':
                    self.analyze_text_menu()
                elif choice == '5':
                    self.smart_decrypt_menu()
                elif choice == '6':
                    self.file_operations_menu()
                elif choice == '7':
                    key = self.cipher.generate_random_key()
                    print(f"🎲 Random key generated: {key}")
                elif choice == '8':
                    self.history_menu()
                elif choice == '9':
                    print("⚙️  Settings will be implemented in future version")
                elif choice == '10':
                    self.help_menu()
                elif choice == '11':
                    print("\n👋 Thanks for using Enhanced Caesar Cipher Suite!")
                    break
                else:
                    print("⚠️  Invalid choice. Please select 1-11.")

                input("\nPress Enter to continue...")

            except KeyboardInterrupt:
                print("\n\n👋 Program interrupted. Goodbye!")
                break
            except Exception as e:
                print(f"❌ An error occurred: {e}")
                input("Press Enter to continue...")



if __name__ == "__main__":
    
    print("🚀 Caesar Cipher Suite - Quick Demo")
    print("-" * 40)

    cipher = CaesarCipher()

    
    text = "Hello, Secret World!"
    shift = 7

    print(f"Original: {text}")

    for mode in ['standard', 'reverse', 'double']:
        encrypted = cipher.encrypt(text, shift, mode)
        decrypted = cipher.decrypt(encrypted, shift, mode)
        print(f"{mode.title():8}: {encrypted} → {decrypted}")

    print("\n🔍 Smart analysis demo:")
    encrypted_text = "KHOOR, ZRUOG!"
    results = cipher.brute_force_with_scoring(encrypted_text)
    best = results[0]
    print(f"Best crack for '{encrypted_text}': shift {best[0]} = '{best[1]}' (score: {best[2]:.1f})")

    print("\n" + "=" * 50)
    print("Starting full interactive program...")
    print("=" * 50)

    
    ui = CaesarCipherUI()
    ui.run()