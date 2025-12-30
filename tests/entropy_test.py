import math
from collections import Counter
from secure_rsg import SecureRSG

rsg = SecureRSG()
data = [rsg.random_int(8) for _ in range(100000)]

counts = Counter(data)
entropy = 0

for count in counts.values():
    p = count / len(data)
    entropy -= p * math.log2(p)

print("Shannon Entropisi:", entropy)
