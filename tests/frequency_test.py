from secure_rsg import SecureRSG

rsg = SecureRSG()
bits = ""

for _ in range(10000):
    bits += bin(rsg.random_int(8))[2:].zfill(8)

ones = bits.count("1")
zeros = bits.count("0")

print("1 sayısı:", ones)
print("0 sayısı:", zeros)
