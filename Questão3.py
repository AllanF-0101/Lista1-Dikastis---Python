print("Ativando a máquina...")

name = str(input()).capitalize()
year = int(input())

#Caso confiável
if year % len(name) == 0 and name != "Frink":
    print(f"Previsão confiável! O rebigulador será real em {year}")
elif year % len(name) == 0 and name == "Frink":
    print("Professor Frink irá inventar o rebigulador?! A máquina deve estar com defeito! Glavin!")

#Caso instável
elif year % len(name) != 0 and name != "Frink":
    print(f"Previsão instável! {name} também deve achar que o rebigulador é ridículo...")
elif year % len(name) != 0 and name == "Frink":
    print("Nem precisava colocar os dados! O rebigulador jamais existiria em qualquer universo!")
