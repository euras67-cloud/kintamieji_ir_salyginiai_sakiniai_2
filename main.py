import random

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
# 1.Sukurkite 4 kintamuosius, kurie saugotų jūsų vardą, pavardę,
# gimimo metus ir šiuos metus (nebūtinai tikrus).
# Parašykite kodą, kuris pagal gimimo metus paskaičiuotų jūsų amžių
# ir naudodamas vardo ir pavardės kintamuosius atspausdintų tokį sakinį :
# "Aš esu Vardenis Pavardenis. Man yra XX metai(ų)".

name="Vaida"
surname="Pociute"
year=1967
year_now=2026

print(f"As esu {name} {surname}. Man yra {year_now-year} metai.")

# 2.Sukurkite du kintamuosius ir naudodamiesi funkcija random.randint(x,x)
# jiems priskirkite atsitiktines reikšmes nuo 0 iki 4.
# Didesnę reikšmę padalinkite iš mažesnės.
# Atspausdinkite rezultatą jį suapvalinę iki 2 skaičių po kablelio.
print("================= uzd 2 ======================")

num1=random.randint(0,4)
num2=random.randint(0,4)
print(f'num1={num1}, num2={num2}')

if num1 != 0 and num2 != 0:
    if num2>num1:
     print(round(num2/num1,2))
    if num1>num2:
     print(round(num1/num2,2))
    if num1 == num2:
        print(1)
else:
    print("/0 negalima")

# 3.Sukurkite tris kintamuosius ir naudodamiesi funkcija random.randint(x,x)
# jiems priskirkite atsitiktines reikšmes nuo 0 iki 25.
# Raskite ir atspausdinkite kintąmąjį turintį vidurinę reikšmę.
print("================== uzd 3 ==================")
num1=random.randint(0,25)#4 6
num2=random.randint(0,25)#24 3
num3=random.randint(0,25)#20 16
num1 = 23
num2 = 20
num3 = 20
print(num1,num2,num3)
# 6 > 3 > 16
# a > b > c
# 3 < 6 < 16
# if b < a < c:
# print(num2)
#  10     15     23
#  23     15     10
if num2 <= num1 <= num3 or num2 >= num1 >= num3:
    print(num1)
elif num1 <= num2 <= num3 or num1 >= num2 >= num3:
    print(num2)
else:
    print(num3)

#
# if num1 > num2 == num3:
#     print(num2)
#
# if num1>num2<num3:
#     print(num1)
# if num1==num3<num2:
#     print(num1)
# if num1==num2<3:
#     print(num1)
# if num1==num2==num3:
#     print(num1)
#
# if num1<num2>num3:
#     print(num3)
# 4.Įvedami skaičiai - a, b, c –kraštinių ilgiai, trys kintamieji
# (naudokite random.randint(x,x) funkciją nuo 1 iki 10).
# Parašykite Python programą, kuri nustatytų, ar galima sudaryti trikampį
# ir atsakymą atspausdintų.
print("================== uzd 4 ==================")

num1=random.randint(1,10)
num2=random.randint(1,10)
num3=random.randint(1,10)

if num1==num2==num3:
    print(True)
else:
    print(False)

# 5.Sukurkite keturis kintamuosius ir random.randint(x,x)
# funkcija sugeneruokite jiems reikšmes nuo 0 iki 2.
# Suskaičiuokite kiek yra nulių, vienetų ir dvejetų. (sprendimui masyvo nenaudoti).
print("================== uzd 5 ==================")

num1=random.randint(0,2)
num2=random.randint(0,2)
num3=random.randint(0,2)
num4=random.randint(0,2)

nuliai=0
vienetai=0
dvejetai=0

for num in [num1,num2,num3,num4]:
    if num==0: nuliai+=1
    elif num == 1: vienetai+=1
    elif num == 2: dvejetai+=1
    print(f"skaiciai:{num1},{num2},{num3},{num4}")
    print(f"nuliu:{nuliai},vienetu:{vienetai},dvejetu:{dvejetai}")

# 6.Naudokite funkcija random.randint(x,x).
# Sukurkite ir atspausdinkite 3 skaičius nuo -10 iki 10.
# Skaičiai mažesni už 0 turi būti  laužtiniuose skliaustuose [],
# 0 -  (), didesni už 0 {}.   [-4],  (0)
print("================== uzd 6 ==================")

# num=random.randint(-10,10)
#
# for_in range(3):
#   if num<0:
#       print(f"[{num}]")
#   elif num==0:
#       print(f"({num})")
#   else:
#       print(f"{{num}}")

# 7.Įmonė parduoda žvakes po 1 EUR. Perkant daugiau kaip 1000 vienetų taikoma 3 % nuolaida,
# daugiau kaip 2000 vienetų- 4 % nuolaida.
# Parašykite programą, kuri skaičiuos žvakių kainą ir
# atspausdintų atsakymą kiek žvakių ir kokia kaina perkama.
# Žvakių kiekį generuokite random.randint(x,x) funkcija nuo 5 iki 3000.
print("================== uzd 7 ==================")

# sugeneruoju kieki
# vieneto_kaina=1
# nuolaida=random.randint(0.03,0.04)
# kiekis=random.randint(5,3000)
# suma_po_nuolaidos=quantity*price_unit*(1-discount)
#
# if kiekis>1000:
#     nuolaida=0.03
# elif (kiekis>2000):
#     nuolaida=0.4
# else:
#     nuolaida=0
#
# print("zvakes:",vienetas)
# print("taikoma nuolaida:",nuolaida*100,"%")
# print("suma po nuoaidos:", round(moketi,2),"€")

# 8.Naudokite funkcija random.randint(x,x).
# Sukurkite tris kintamuosius su atsitiktinėm reikšmėm nuo 0 iki 100.
# Paskaičiuokite jų aritmetinį vidurkį. Ir aritmetinį vidurkį atmetus tas reikšmes,
# kurios yra mažesnės nei 10 arba didesnės nei 90. Abu vidurkius atspausdinkite.
# Rezultatus apvalinkite iki sveiko skaičiaus.
print("================== uzd 8 ==================")

# sugeneruoju skaicius
num1=random.randint(0,100)
num2=random.randint(0,100)
num3=random.randint(0,100)

skaiciai=[num1,num2,num3]
print(f"sugeneruoti skaiciai:{skaiciai}")

# skaiciuoju vidurki, len - siuo atveju, tai 3 vnt kintamuju
vidurkis = {round(sum(skaiciai)/ len(skaiciai))}

print(vidurkis)

# aritmetinį vidurkis atmetus reikšmes, kurios < 10 arba > 90.
# filtruoju skaicius
filtruoti_skaiciai = [n for n in skaiciai if 10<=n<=90]
if len(filtruoti_skaiciai) >0:
    filtruotas_vidurkis = {round(sum(filtruoti_skaiciai)/ len(filtruoti_skaiciai))}
else:
    filtruotas_vidurkis = 0

print(f"filtruotas vidurkis (be <10 ir >90): {filtruotas_vidurkis}")

# 9P.Padarykite skaitmeninį laikrodį, rodantį valandas, minutes ir sekundes.
# Valandom, minutėm ir sekundėm sugeneruoti panaudokite funkciją random.randint(x,x).
# Sugeneruokite skaičių nuo 0 iki 300. Tai papildomos sekundės.
# Skaičių pridėkite prie jau sugeneruoto laiko.
# Atspausdinkite laikrodį prieš ir po sekundžių pridėjimo ir pridedamų sekundžių skaičių.
print("================== uzd 9 ==================")

# sugeneruoju pradini laika
valandos=random.randint(0, 23)
minutes=random.randint(0, 59)
sekundes=random.randint(0, 59)

# apibreziu kuriama funkcija (tvarkingam laiko atvaizdavimui)
# h:02 - jei laikas vienzenklis, prides 0 priekyje
def laiko_formatavimas(h,m,s):
    return f"{h:02}:{m:02}:{s:02}"

print(f"pradinis laikas:{laiko_formatavimas(valandos,minutes,sekundes)}")

#  sugeneruoju papildomas sekundes
papildomos_sekundes = random.randint(0,300)

print(f"prideti sekundziu:{papildomos_sekundes}")

# papildomas sekundes prideti prie laiko (laikas sekundemis + papildomos sekundes)
# valandos+3600 - pervirsis nueina i minutes ir t.t.
viso_sekundziu = valandos * 3600 + minutes * 60 + sekundes + papildomos_sekundes

# perskaiciuoju nauja laika (% 24 - laikas po 23:59:59 prasides nuo 00:00:00)
naujos_valandos = (viso_sekundziu // 3600) % 24
naujos_minutes = (viso_sekundziu % 3600)//60
naujos_sekundes = viso_sekundziu % 60

print(f"naujas laikas:{laiko_formatavimas(naujos_valandos,naujos_minutes,naujos_sekundes)}")

# 10P.Naudokite funkcija random.randint(x,x).
# Sugeneruokite 6 kintamuosius su atsitiktinem reikšmėm nuo 1000 iki 9999.
# Atspausdinkite reikšmes viename stringe (eileje), išrūšiuotas nuo didžiausios iki mažiausios,
# atskirtas tarpais. Naudoti ciklų ir masyvų NEGALIMA.
print("================== uzd 10 ==================")

# sugeneruoju skaicius
num1=random.randint(1000,9999)
num2=random.randint(1000,9999)
num3=random.randint(1000,9999)
num4=random.randint(1000,9999)
num5=random.randint(1000,9999)
num6=random.randint(1000,9999)

# rusiuoju nuo min iki max
reiksme1=min(num1,num2,num3,num4,num5,num6)
reiksme2=max(num1,num2,num3,num4,num5,num6)


git config --global user.name "euras67-debesis"
git config --global user.email "euras67@gmail.com"

