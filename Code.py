alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
def caesar(original_text, shift_amount, encode_or_decode):


    if encode_or_decode == "encode":


        def encrypt(original_text, shift_amount):
            cipher_text = ""
            for letter in original_text:
                if letter not in alphabet:
                    cipher_text = cipher_text + letter
                else:

                    shifted_position = alphabet.index(letter) + shift_amount
                    shifted_position %= len(alphabet)
                    cipher_text += alphabet[shifted_position]
            print(f"Here is the encrypted result: {cipher_text}")
        encrypt(original_text, shift_amount)
    else:

        def decrypt(original_text, shift_amount):
            decoded_txt = ""
            for letter in original_text:
                pos = alphabet.index(letter) - shift_amount
                pos %= len(alphabet)
                decoded_txt += alphabet[pos]
            print(f"Here is your decrypted text: {decoded_txt}")
        decrypt(original_text, shift_amount)






direction= input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
text = input("Type your message:\n").lower()
shift = int(input("Type the shift number:\n"))

caesar(original_text=text, shift_amount=shift, encode_or_decode=direction)



