# Sizga sonlardan tashkil topgan list beriladi. `get_even_numbers()` funksiyasini yozing.
# Funksiya list ichidan
# faqat juft sonlarni ajratib, yangi list sifatida qaytarsin.
nums = [12, 5, 8, 21, 4, 15, 7, 10]
def get_even_numbers(raqam:list)->list:
    yangi=[]
    for i in nums: 
        if i%2==0:
            yangi.append(i)
    return yangi
print(get_even_numbers(nums))