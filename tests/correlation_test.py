from secure_rsg import SecureRSG

rsg = SecureRSG()
values = [rsg.random_int(32) for _ in range(10000)]

matches = sum(1 for i in range(len(values)-1) if values[i] == values[i+1])
print("Ardışık eşleşme:", matches)
