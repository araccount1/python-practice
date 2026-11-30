message = input()
cipher_key_1 = int(input())
cipher_key_2 = int(input())
cipher_key_3 = int(input())

encrypted_message = ''
counter = 0

                
for letter in message:
    if letter.isalpha():
        if counter % 3 == 0:
            cipher_key = cipher_key_1
        elif counter % 3 == 1:
            cipher_key = cipher_key_2
        else:
            cipher_key = cipher_key_3
        if letter.isupper():
            base = ord('A')
        else:
            base = ord('a')
        
        counter += 1
        message_num = (ord(letter)) - base
        message_num = (message_num + cipher_key) % 26
        encrypted_message += chr(message_num + base)
        
    else:
        encrypted_message += letter

            
        
print(encrypted_message)
        
        
