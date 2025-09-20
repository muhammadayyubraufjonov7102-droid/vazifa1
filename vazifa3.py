# Product nomli sinf yarating.
# Atributlari: name (mahsulot nomi), price (narx), va quantity (mavjud miqdor).
# sell(amount) metodi – mahsulot sotish (agar yetarli miqdorda bo‘lsa).
# restock(amount) metodi – mahsulotni zaxiraga qo‘shish.
# Mahsulot sotilganida jami tushumni qaytaring.

class Product:
    def __init__(self, name, price, quantity ):

        self.name=name
        self.price=price
        self.quantity=quantity
    def sell(self, amount):
        if amount<=self.quantity:
            self.quantity-=amount
            summa=amount*self.price
            print(f"{amount} dona sotildi. Tushum:{summa}")
            return summa
        else:
            print("yetrli emas")
    def restock(self, amount):
        self.quantity+=amount
        print(f"{amount} dona qo'shildi, yangi miqdor:  {self.quantity}")

product=Product("Kompyuter", 4_000_000, 4)
product.sell(2)
product.sell(3)
product.restock(7)

print(product.quantity)
print(product.sell)
print(product.sell(2))