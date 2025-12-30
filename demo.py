from secure_rsg import SecureRSG

rsg = SecureRSG()

print("128-bit rastgele sayı:")
print(rsg.random_int(128))

print("\n256-bit rastgele sayı:")
print(rsg.random_int(256))

print("\n512-bit rastgele sayı:")
print(rsg.random_int(512))
