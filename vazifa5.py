# Product nomli class yarating va 5 - 10 ta mahsulot objectini yarting . Barcha  mahsulotlar orasida eng arzon va eng qimmat mahsulotni ekranga chiqaring.
products=[]
class Product:
    def __init__(self, name, price):
        self.name=name
        self.price=price
        products.append(self)
    def __repr__(self):
        return f" {self.name} {self.price} so'm! "
                
p1=Product("olma", 5_000)
p2=Product("shaftoli", 7_000)
p3=Product("nok", 10_000)
eng_qimmat=products[0]
eng_arzon=products[0]
for product in products:
    if product.price>eng_qimmat.price:
        eng_qimmat=product
    if product.price<eng_arzon.price:
        eng_arzon=product
print("Eng qimmat mahsulot: " ,eng_qimmat)
print("Eng arzoni: ", eng_arzon)

print(products)



