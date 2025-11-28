def valyuta_uzs_usd():
tanlov = int(input("Tanlang:1(usd->uzs),2(uzs->usd)"))
if tanlov==1:
    valyuta = "usd"
else:
    valyuta = "uzs"
qiymat = float(input(f"Necha{valyuta}:"))

if tanlov==1:
    natija  = (qiymat*12000,2)
    print(f"Natija:{natija}so'm ")
elif tanlov == 2:
    natija = round(qiymat/12000,2)
    print(f"Natija: {natija} dollar")
else:
print("Qiymat noto'g'ri kiritildi.")
def daraja():
    a = int(input('sonni kiriting: '))
    b = int(input("darajani kiriting: "))
    print(f"{a} ning {b}-darajasi: {a**b}")

