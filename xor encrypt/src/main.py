def encrypt(text,key):
    key = int(key, 2)
    res=""
    for char in text:
        encrypted_char = chr(ord(char) ^ key)
        res += encrypted_char
    return res

def main():
    print(encrypt(encrypt("hi", "101011000"),"101011000"))
if __name__ == '__main__':
    main()
