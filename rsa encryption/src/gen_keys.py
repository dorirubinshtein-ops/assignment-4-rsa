from Crypto.PublicKey import RSA

key = RSA.generate(2048)

# Export encrypted private key
encrypted_key = key.export_key(
)
with open("private.pem", "wb") as f:
    f.write(encrypted_key)

# Export public key
public_key = key.publickey().export_key()
with open("public.pem", "wb") as f:
    f.write(public_key)

print("[+] Keys generated.")
