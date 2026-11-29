# 3. შექმენით nested dictionary სახელად game, რომელშიც შეინახავთ თამაშის ინფორმაციას.
# მას უნდა ჰქონდეს player და weapon ობიექტები. player-ში შეინახეთ მოთამაშის სახელი, level და health, ხოლო weapon-ში იარაღის სახელი, damage და rarity.
# შეცვალეთ მოთამაშის level, health და იარაღის damage. საბოლოოდ გამოიტანეთ განახლებული ინფორმაცია.

game = {
    "player": {
        "name": "temo",
        "level": 1,
        "health": 100
    },
    "weapon": {
        "name": "katana",
        "damage": 50,
        "rarity": "rare"
    }
}


game["player"]["level"] = 2
game["player"]["health"] = 85
game["weapon"]["damage"] = 25

print(game["player"])
print(game["weapon"])