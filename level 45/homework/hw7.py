#დავალება 7:
#დაწერეთ ფუნქცია, რომელიც მიიღებს რიცხვს და დააბრუნებს მის ფაქტორიალს. მაგალითად, 5-ის ფაქტორიალია 120.

def smth(n):
    result = 1
    for i in range(2, n + 1):
        result = i
    return result


num = int(input("enter num: "))
if num < 0:
    print("doesnt have factorial ")
else:
    print(f"{num} its factorial", smth(num))
