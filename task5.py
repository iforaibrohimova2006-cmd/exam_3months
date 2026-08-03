# Internet do‘konidagi savdolar berilgan. Har bir tuple `(mijoz, summa)` ko‘rinishida. `analyze_sales()`
# funksiyasi yordamida har bir mijozning jami savdosini, eng ko‘p savdo qilgan mijozni va jami savdosi 250
# dan katta bo‘lgan mijozlarni toping
def analyze_sales(n:list)->list:
    yangi=dict()
    max=0
    engkop=""
    for i in n:
        ism=i[0]
        summa=i[1]
        if ism not in yangi:
            yangi[ism]=summa
        else: yangi[ism]=yangi[ism]+summa 
    for ism, summa in yangi.items():
       
        if summa>max:
            max=summa
            engkop=ism
    print(" \n- - - - - - - - - - - - - -")
    print(f"Eng kop xarid {engkop} da!")
    print(" - - - - - - - - - - - - - -\n250 dan yuqori bo'lgan savdo")
    print(" - - - - - - - - - - - - - -")
    for ism, summa in yangi.items():
        if summa>250:
            print(f"| {ism:5} | {summa:3} |") 
    return yangi


        
    
        
        
        
        
    

sales = [
 ("Ali", 120),
 ("Vali", 250),
 ("Ali", 180),
 ("Hasan", 90),
 ("Vali", 150),
 ("Hasan", 210),
 ("Ali", 100)
]
print(analyze_sales(sales))
