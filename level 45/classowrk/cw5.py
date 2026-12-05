# 5.დაწერე ფუქნცია რომელიც ითვლის ნითების ფასს და ფასდაკლების პროცენტს და აბრუნებს სააბოლოო ფასს ფასდაკლების შემდეგ.

def saboloo_fasi(fasi, fasdakleba_procenti):
    fasdakleba = fasi * fasdakleba_procenti / 100
    return fasi - fasdakleba

print(saboloo_fasi(200, 25))
print(saboloo_fasi(400, 40))
print(saboloo_fasi(120, 75))