import random
from nhanvat import nhanvat
class nguoichoi(nhanvat):
    def __init__(self, ten="", mau=100, atack=10, mana=100):
        super().__init__(ten, mau, atack)
        self.mana = mana
    def tancong(self, doithu):
        print("\n1.DANH THUONG", "2.XIEN XICH DIA NGUC", "3.HANH QUYET", sep="\t")
        chon = int(input("Chon skill: "))
        if (chon == 1):
            super().tancong(doithu)
        elif(chon == 2):
            if(self.mana >=30):
                dame = self.atack * 2
                self.mana -= 30
                doithu.mau -= dame
                if(doithu.mau < 0):
                    doithu.mau =0
                print(f"{self.ten} da dung XIEN XICH DIA NGUC len {doithu.ten} gay ra {dame} dame!!")
            else:
                print("Khong du mana")
        elif(chon == 3):
            if(self.mana >= 70):
                dame = self.atack * random.randint(1,5)
                self.mana -= 70
                doithu.mau -= dame
                if(doithu.mau < 0):
                    doithu.mau =0
                print(f"{self.ten} da dung HANH QUYET len {doithu.ten} gay ra {dame} dame!!")
            else:
                print("Khong du mana")
        else:
            print("Lua chon sai")
    