# 🔐 Güçlü Rastgele Sayı Üreteci (CSPRNG)

Bu projede, kriptografik olarak güçlü bir rastgele sayı üreteci (RSG)
tasarlanmış ve uygulanmıştır.

Üreteç, işletim sistemi entropisi ve HMAC-SHA256 algoritması kullanılarak
oluşturulmuş olup, NIST HMAC-DRBG mantığına dayanmaktadır.

---

## 🎯 Projenin Amacı

- Rastgele sayı üretiminin kriptografideki önemini göstermek
- Zayıf RNG ile güçlü CSPRNG arasındaki farkı ortaya koymak
- Tahmin edilemez ve pratikte kırılamaz bir RSG geliştirmek

---

## 🧠 Kullanılan Yöntemler

- `os.urandom()` → İşletim sistemi entropi kaynağı
- HMAC-SHA256 → Kriptografik karma fonksiyonu
- İç durum (state) sürekli güncellenir
- İleri ve geri tahmin edilemezlik (forward & backward secrecy)

---

## 🚀 Kullanım

```python
from secure_rsg import SecureRSG

rsg = SecureRSG()
print(rsg.random_int(256))
