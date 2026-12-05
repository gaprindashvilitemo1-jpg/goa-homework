# 2.დაწერე ფუნქცია რომელი იღებს მთელს რიცხვს და ამოწმებს ლუწია თუ კენტი თუ ლუწია დაბრუნოს "ლუწი", და თუ კენტია  "კენტი" მოითხოვეთ რიცხვები მომხამრებლისგან.

def even_or_odd(ricxvi):
    if ricxvi % 2 == 0:
        return "even"
    else:
        return "odd"

ricxvi = int(input("enter num: "))
print(even_or_odd(ricxvi))