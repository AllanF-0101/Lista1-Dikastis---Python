grade1 = float(input())
grade2 = float(input())
grade3 = float(input())
qtd_aulas = int(input())
qtd_faltas = int(input())

presence = (1 - (qtd_faltas / qtd_aulas)) * 100
average = (grade1 + grade2 + grade3)/3
print(f"Chris, você conseguiu média {average:.2f} e {presence:.2f}% de presença.")

if average >= 8 and presence >= 75:
    print("Chris está APROVADO por nota e por presença! 🎉")
    print("Pisante maneiro, Chris! Agora é só torcer pros outros não vacilarem.")
elif (average >= 7 and average < 8) and presence >= 75:
    print("Chris está APROVADO! ✅")
    print("Sacomé, né? Passou raspando, mas a pizza ainda ficou longe.")
elif average >= 7 and presence < 75:
    print("Chris ESTÁ REPROVADO por FALTA. ❌")
    print("Trágico! Não adianta só saber, tem que aparecer.")
elif average < 7 and presence >= 75:
    print("Chris ESTÁ REPROVADO por NOTA. ❌")
    print("Chris, já pro seu quarto ou eu vou te bater até você virar o avesso!")
else:
    print("Chris ESTÁ REPROVADO por NOTA e por FALTA. ❌")
    print("Chris, você perdeu o juízo? Eu trouxe você para esse mundo e posso muito bem tirar você dele.")