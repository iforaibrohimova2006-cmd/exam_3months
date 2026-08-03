# Talabalar va ularning imtihon ballari berilgan. 60 yoki undan yuqori
# ball olgan talabalar imtihondan o‘tgan
# hisoblanadi. `get_passed_students()` funksiyasi faqat o‘tgan talabalarni 
# yangi dictionary qilib qaytarsin.
def get_passed_students(dct: dict)->dict:
    yangi=dict()
    for ism, ball in dct.items():
        if ball>60:
            if ism not in yangi:
                yangi[ism]=ball
    return yangi         

students = {
 "Ali": 78,
 "Vali": 91,
 "Hasan": 65,
 "Olim": 88,
 "Sardor": 54
}
print(get_passed_students(students))