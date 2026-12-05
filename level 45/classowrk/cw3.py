# 3.დაწერე ფუნქცია რომელიც აბრუნებს სამი რიცხვიდან ყველაზე დიდის (არ გამოიყენო max-ი)

def udidesi(a, b, c):
    udidesi_ricxvi = a

    if b > udidesi_ricxvi:
        udidesi_ricxvi = b

    if c > udidesi_ricxvi:
        udidesi_ricxvi = c

    return udidesi_ricxvi

print(udidesi(5, 6, 129482384))
print(udidesi(134111516, 2, 7))
print(udidesi(4, 131314515213145125, 9))