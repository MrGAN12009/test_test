# def funk1(n):
#     return n * n

# for i in range(10):
#     print(funk1(i))

try:
    age = int(input("Введите ваш возраст: "))
except ValueError:
    print("Неверно")
else:
    print(f"Через 100 лет вам будет -", age + 100)