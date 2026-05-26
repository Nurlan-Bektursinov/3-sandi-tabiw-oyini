import random
print("Sanlar 1 menen 10 sani araliginda!!! 1 menen 10 da kiredi!!!")
a = random.randint(1, 9)
b = random.randint(1, 9)
c = random.randint(1, 9)
san1 = False
san2 = False
san3 = False
while not (san1 and san2 and san3):
    if not san1:
        d = int(input("1-sandi kirgizin: "))
        if d == a:
            san1 = True
    if not san2:
        e = int(input("2-sandi kirgizin: "))
        if e == b:
            san2 = True
    if not san3:
        f = int(input("3-sandi kirgizin: "))
        if f == c:
            san3 = True
    if san1:
        print(f"1-san: {a}")
    else:
        print("1-san: *")

    if san2:
        print(f"2-san: {b}")
    else:
        print("2-san: *")

    if san3:
        print(f"3-san: {c}")
    else:
        print("3-san: *")