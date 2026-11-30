message = input()
cipher_key = int(input())

encrypted_message = ''

for letter in message:
    if letter == ' ':
        encrypted_message += ' '
    else:
        message_num = (ord(letter)) - ord('A')
        message_num = (message_num + cipher_key) % 26
        encrypted_message += chr(message_num + ord('A'))
        
print(encrypted_message)
        
        