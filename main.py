try:
    x = int(input("ВВедите ваш возраст:"))
except BaseException as ex:
    print(ex)
else:
    print(x)