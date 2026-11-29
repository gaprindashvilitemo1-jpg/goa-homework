# 2. შექმენით nested dictionary სახელად school, რომელშიც შეინახავთ სკოლის ინფორმაციას. მას უნდა ჰქონდეს student, teacher და classroom ობიექტები. 
# თითოეულ ობიექტში შეინახეთ მინიმუმ 3 ინფორმაცია. გამოიტანეთ ტერმინალში ყველა ობიექტის მონაცემები.

school = {
    "student": {
        "name": "nika",
        "age": 16,
        "grade": 11
    },
    "teacher": {
        "name": "ana",
        "subject": "math",
        "experience": 7
    },
    "classroom": {
        "number": 100,
        "floor": 2,
        "capacity": 10
    }
}

print(school["student"])
print(school["teacher"])
print(school["classroom"])