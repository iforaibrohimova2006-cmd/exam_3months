# Har bir buyurtma `(mijoz, mahsulot, miqdor, bitta_mahsulot_narxi)` ko‘rinishida. `analyze_orders()`
# funksiyasini yozing. Mijozlar qancha pul sarflaganini, eng ko‘p sarflagan mijozni, umumiy qiymati 200$ dan
# katta buyurtmalarni va har bir mahsulotdan nechta dona sotilganini toping.

def analyze_orders(n:list)->list:
    yangi=dict()
    max=0
    engkop=""
    engqimmat=""
    sotilgan={}
    for i in n:
        ism=i[0]
        mahsulot=i[1]
        dona=i[2]
        summa=i[3]
        
        if ism not in yangi:
            yangi[ism]=summa*dona
        else: yangi[ism]=yangi[ism]+summa*dona 
    for ism, summa in yangi.items():
       
         if summa>max:
             max=summa
             engkop=ism
    print("--------------------------")
    print(f"eng kop xarid {engkop} da")
    print("--------------------------")
    print("200$ dan yuqori xaridlar: ")
    print("-----------------------------")
    for i in n:
            ism=i[0]
            mahsulot=i[1]
            dona=i[2]
            summa=i[3]
            if summa*dona>200:
                print(f"| {ism:5} | {mahsulot:7} | {dona:1} | {summa:3} |")
    for i in n:
                ism=i[0]
                mahsulot=i[1]
                dona=i[2]
                summa=i[3]
                if mahsulot not in sotilgan:
                    sotilgan[mahsulot]=dona
                else: sotilgan[mahsulot]=sotilgan[mahsulot]+dona
    print("-----------------------------")
    print("Sotilgan mahsulotlar: ")
    print(sotilgan)
    print("--------------------------")
    print("Umumiy xaridlar summasi: ")
    
    return yangi

orders = [
 ("Ali", "Laptop", 1, 800),
 ("Vali", "Mouse", 2, 25),
 ("Ali", "Keyboard", 1, 70),
 ("Hasan", "Monitor", 2, 180),
 ("Vali", "Laptop", 1, 800),
 ("Ali", "Mouse", 3, 25)
]
print(analyze_orders(orders))