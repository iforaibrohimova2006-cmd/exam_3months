# Sonlar listi berilgan. Avval `filter()` yordamida faqat juft sonlarni ajrating. Keyin `map()` yordamida ularning
# kvadratini hisoblang
nums = [3, 8, 11, 14, 17, 20, 25, 30]
print(list(map(lambda x: x**2, filter(lambda x: x%2==0, nums))))