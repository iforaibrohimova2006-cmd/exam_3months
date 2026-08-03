# Ikki guruh o‘quvchilari berilgan. Funksiya yordamida: ikkala guruhda ham bor; faqat A guruhida bor; faqat
# bittagina guruhda bor o‘quvchilarni toping.

import os 
os.system("cls")

group_a = ["Ali", "Vali", "Hasan", "Olim", "Sardor"]
group_b = ["Vali", "Olim", "Jasur", "Bekzod"]
natija1=set(group_a)&set(group_b)
natija2=set(group_a)-set(group_b)
natija3=set(group_a)^set(group_b)
print(natija1)
print(natija2)
print(natija3)