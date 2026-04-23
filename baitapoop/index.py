from nguoichoi import nguoichoi
from quai import quai
player = nguoichoi("Hero",100,10,100)
npc = quai("Terminator",100,10)

while(player.consong() and npc.consong()):
    print("\n===TRANG THAI===")
    print("\tTen: {0}\tMau: {1}\tMana: {2}".format(player.ten, player.mau, player.mana))
    print("\tTen: {0}\tMau: {1}".format(npc.ten, npc.mau))
    player.tancong(npc)
    if(npc.consong()):
        npc.tancong(player)

print("\n===KET QUA===")
if(player.consong()):
    print("BAN LA NGUOI THANG")
else:
    print("BAN LA NGUOI THUA CUOC")