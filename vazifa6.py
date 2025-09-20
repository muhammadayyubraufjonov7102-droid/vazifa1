
#  Library class yarating. Kitoblar ro‘yxatini saqlasin (books:dict ), Kitob qo‘shish, o‘chirish, qidirish metodlari (add_book, remove_book, find_by_title) yozing. 
kutubxona={}
class Library:

    def __init__(self, book_name):
        self.book_name=book_name
        kutubxona.update({"book":book_name})
    def add_book( self, book):
        kutubxona.update({"book": book})
        return f"{book} kitobi ro'yhatga qo'shildi!"
    def remove_book(self, book):
        for key , value in list( kutubxona.items()):
            if value==book:
                kutubxona.pop(key)
                print(f"{book} kitobi royhatdan chiqarildi!")
    def   find_by_title(book):
        for key, value in list(kutubxona.items()):
            if value==book:
                return "mavjud"
            else:
                return "bunday kitob mavjud emas"

l1=Library("Kecha va kunduz") 
l1.add_book("O'tgan kunlar")
l1.find_by_title("Ufq")
l1.remove_book("Kecha va kunduz")
print(kutubxona)



