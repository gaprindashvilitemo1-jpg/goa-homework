# 4.დაწერე ფუნქცია რომელიც ამოწმბს მოცემული წელი ნაკიანია თუ არა. პირობა: წელი ნაკიანია თუ იყოფა 4 ზე და არ იყოფა 100 ზე ან იყოფა 400 ზე


def nakiania(weli):
    if weli % 4 == 0 and weli % 100 != 0 or weli % 400 == 0:
        return True
    else:
        return False

print(nakiania(2020))
print(nakiania(2010))
print(nakiania(1990))
print(nakiania(674))