#დავალება 2:
#დაწერეთ ფუნქცია, რომელიც მიიღებს რიცხვს და შეამოწმებს, დადებითია, უარყოფითი თუ ნულის ტოლი. ფუნქციამ უნდა დააბრუნოს შესაბამისი ტექსტი. რიცხვი შემოაყვანინეთ მომხმარებელს.

def number(n):
    if n > 0:
        return "dadebiti"
    elif n < 0:
        return "uaryofiti"
    else:
        return "nulis toli"


num = float(input("enter num: "))
print(number(num))