import random
class nhanvat:
    def __init__(self, ten ="", mau =100, atack=10):
        self.ten = ten
        self.mau = mau
        self.atack = atack
    def tancong(self, doithu):
        doithu.mau -= self.atack
        if(doithu.mau < 0):
            doithu.mau =0
        print(f"{self.ten} da gay ra {self.atack} dame len {doithu.ten}...")
    def consong(self):
        return self.mau >0