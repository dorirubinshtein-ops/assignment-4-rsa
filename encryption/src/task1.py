alphabet_tuple = (
    'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w',
    'x', 'y', 'z'
)
def caesar_encrypt(plain_text, shift):
    e_text=""
    for char in plain_text:
        i = (alphabet_tuple.index(char)+shift)%26
        e_text+=alphabet_tuple[i]
    return e_text
def ceaser_decrypt(plain_text,shift):
    return caesar_encrypt(plain_text,-shift)
print(ceaser_decrypt(caesar_encrypt("hello",100),10))
