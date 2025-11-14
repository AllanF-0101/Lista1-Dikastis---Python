#Número de artigo de cada estudande
Num_art_Sheldon = int(input())
Num_art_Leonard = int(input())
Num_art_Raj = int(input())
Num_art_Howard = int(input())

#Número de experimento de cada estudante
Num_exp_Sheldon = int(input())
Num_exp_Leonard = int(input())
Num_exp_Raj = int(input())
Num_exp_Howard = int(input())

#Cálculo de pontuação de cada um deles
pontuacao_Sheldon = (Num_art_Sheldon * 2) + (Num_exp_Sheldon * 3)
pontuacao_Leonard = (Num_art_Leonard * 2) + (Num_exp_Leonard * 3)
pontuacao_Raj = (Num_art_Raj * 2) + (Num_exp_Raj * 3)
pontuacao_Howard = (Num_art_Howard * 2) + (Num_exp_Howard * 3)

maior_pontuacao = max(pontuacao_Sheldon, pontuacao_Howard, pontuacao_Leonard, pontuacao_Raj);

print("Pontuação final: ")
print("Sheldon: ", pontuacao_Sheldon)
print("Leonard: ", pontuacao_Leonard)
print("Raj: ", pontuacao_Raj)
print("Howard: ", pontuacao_Howard)
print()

if pontuacao_Sheldon == maior_pontuacao:
    print("O cientista da semana é: Sheldon")
    print("Não é atoa que ele ganhou o prêmio Nobel")
elif pontuacao_Leonard == maior_pontuacao:
    print("O cientista da semana é: Leonard")
    print("A vitória dele prova que aguentar o Sheldon já é um experimento científico por si só.")
elif pontuacao_Raj == maior_pontuacao:
    print("O cientista da semana é: Raj")
    print("Ele comemora... mas ainda precisa da ajuda do cachorro para falar com mulheres.")
elif pontuacao_Howard == maior_pontuacao:
    print("O cientista da semana é: Howard")
    print("Um pequeno passo para a ciência, um grande salto para alguém com mestrado.")
