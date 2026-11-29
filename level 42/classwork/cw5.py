# 5. შექმენით nested dictionary სახელად library, რომელშიც შეინახავთ 3 წიგნის ინფორმაციას.
# თითოეულ წიგნს უნდა ჰქონდეს title, author, pages და available მონაცემები. დაამატეთ მეოთხე წიგნი,
# შემდეგ for ციკლების გამოყენებით გადაუარეთ ყველა წიგნს და გამოიტანეთ თითოეული წიგნის ყველა ინფორმაცია. ასევე შექმენით nested list სახელად grades,
#  რომელშიც შეინახავთ 3 მოსწავლის ქულებს და for ციკლების გამოყენებით გამოიტანეთ ყველა მოსწავლის ყველა ქულ

library = {
    "book1": {
        "title": "ვეფხისტყაოსანი",
        "author": "შოთა რუსთაველი",
        "pages": 320,
        "available": True
    },
    "book2": {
        "title": "1984",
        "author": "ჯორჯ ორუელი",
        "pages": 328,
        "available": True
    },
    "book3": {
        "title": "პატარა უფლისწული",
        "author": "ანტუან დე სენტ-ეგზიუპერი",
        "pages": 96,
        "available": False
    }
}

library["book4"] = {
    "title": "ჰარი პოტერი",
    "author": "ჯ. კ. როულინგი",
    "pages": 223,
    "available": True
}


for key, info in library.items():
    print(key)
    for key1, value in info.items():
        print(f"{key}: {value}")


grades = [
    [85, 90, 78, 92],
    [70, 88, 95, 80],
    [91, 84, 89, 94]
]


for student_grades in grades:
    for grade in student_grades:
        print(grade)

