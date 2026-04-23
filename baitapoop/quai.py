from nhanvat import nhanvat
import random

class quai(nhanvat):
    def __init__(self, ten="", mau=100, atack=10):
        super().__init__(ten, mau, atack)
    def tancong(self, doithu):
        dame = self.atack * random.randint(1,5)
        doithu.mau -= dame
        if(doithu.mau < 0):
            doithu.mau =0
        print(f"{self.ten} da gay ra {dame} len {doithu.ten}")
        