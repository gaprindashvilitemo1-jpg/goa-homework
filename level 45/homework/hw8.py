#დავალება 8:
#დაწერეთ ფუნქცია, რომელიც მიიღებს ორ რიცხვს და მათ შორის არსებულ ყველა რიცხვს დაბეჭდავს. გამოიყენეთ ფუნქცია სხვადასხვა მნიშვნელობებზე.

def print_between(a, b):
    if a > b:
        a, b = b, a
    for i in range(a + 1, b):
        print(i)



print("numbers between 2 and 7:")
print_between(2, 7)

print("numbers between 10 and 15:")
print_between(10, 15)

print("numbers between 8 and 3:")
print_between(8, 3)