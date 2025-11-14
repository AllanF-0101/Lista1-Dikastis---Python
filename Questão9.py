p1, p2, p3, p4 = str(input()).capitalize(), str(input()).capitalize(), str(input()).capitalize(), str(input()).capitalize()
vencedor_bocatona = ''
perdedor_bocatona = ''
finalista1 = ''
finalista2 = ''
ganhador = ''
eliminado_corrida = ''

print("Bem-vindos ao Jimmy Jab!")
if p1 != 'Terry' and p2 != 'Terry' and p3 != 'Terry' and p4 != 'Terry' and p1 != 'Holt' and p2 != 'Holt' and p3 != 'Holt' and p4 != 'Holt':
    
    print("Nosso primeiro evento é...\nA Bocatona!")
    if p1 == "Scully" or p2 == "Scully" or p3 == "Scully" or p4 == "Scully":
        print("Scully leva a melhor, não tem como competir com ele.")
        perdedor_bocatona = input().capitalize()
    else:
        vencedor_bocatona = input().capitalize()
        perdedor_bocatona = input().capitalize()
        print(f"{vencedor_bocatona} levou a melhor na Bocatona!")
    print(f"{perdedor_bocatona} não avançou para a próxima fase!")
                #Corrida volumosa ;-;
    print("O segundo evento é A corrida volumosa!")
    if perdedor_bocatona == p1:
        tempo_p2 = int(input())
        tempo_p3 = int(input())
        tempo_p4 = int(input())
        if tempo_p2 <= tempo_p3 and tempo_p3 <= tempo_p4:
            finalista1 = p2
            finalista2 = p3
            eliminado_corrida = p4
        elif tempo_p3 <= tempo_p2 and tempo_p2 <=tempo_p4:
            finalista1 = p3
            finalista2 = p2
            eliminado_corrida = p4
        elif tempo_p2 <= tempo_p4 and tempo_p4 <= tempo_p3:
            finalista1 = p2
            finalista2 = p4
            eliminado_corrida = p3
        elif tempo_p3 <= tempo_p4 and tempo_p4 <= tempo_p2:
            finalista1 = p3
            finalista2 = p4
            eliminado_corrida = p2
        elif tempo_p4 <= tempo_p2 and tempo_p2 <= tempo_p3:
            finalista1 = p4
            finalista2 = p2
            eliminado_corrida = p3
        elif tempo_p4 <= tempo_p3 and tempo_p3 <= tempo_p2:
            finalista1 = p4
            finalista2 = p3
            eliminado_corrida = p2

    elif perdedor_bocatona == p2:
        tempo_p1 = int(input())
        tempo_p3 = int(input())
        tempo_p4 = int(input())
        if tempo_p1 <= tempo_p3 and tempo_p3 <= tempo_p4:
            finalista1 = p1
            finalista2 = p3
            eliminado_corrida = p4
        elif tempo_p3 <= tempo_p1 and tempo_p1 <= tempo_p4:
            finalista1 = p3
            finalista2 = p1
            eliminado_corrida = p4
        elif tempo_p1 <= tempo_p4 and tempo_p4 <= tempo_p3:
            finalista1 = p1
            finalista2 = p4
            eliminado_corrida = p3
        elif tempo_p3 <= tempo_p4 and tempo_p4 <= tempo_p1:
            finalista1 = p3
            finalista2 = p4
            eliminado_corrida = p1
        elif tempo_p4 <= tempo_p1 and tempo_p1 <= tempo_p3:
            finalista1 = p4
            finalista2 = p1
            eliminado_corrida = p3
        elif tempo_p4 <= tempo_p3 and tempo_p3 <= tempo_p1:
            finalista1 = p4
            finalista2 = p3
            eliminado_corrida = p1

    elif perdedor_bocatona == p3:
        tempo_p1 = int(input())
        tempo_p2 = int(input())
        tempo_p4 = int(input())
        if tempo_p2 <= tempo_p1 and tempo_p1 <= tempo_p4:
            finalista1 = p2
            finalista2 = p1
            eliminado_corrida = p4
        elif tempo_p1 <= tempo_p2 and tempo_p2 <= tempo_p4:
            finalista1 = p1
            finalista2 = p2
            eliminado_corrida = p4
        elif tempo_p2 <= tempo_p4 and tempo_p4 <= tempo_p1:
            finalista1 = p2
            finalista2 = p4
            eliminado_corrida = p1
        elif tempo_p1 <= tempo_p4 and tempo_p4 <= tempo_p2:
            finalista1 = p1
            finalista2 = p4
            eliminado_corrida = p2
        elif tempo_p4 <= tempo_p2 and tempo_p2 <= tempo_p1:
            finalista1 = p4
            finalista2 = p2
            eliminado_corrida = p1
        elif tempo_p4 <= tempo_p1 and tempo_p1 <= tempo_p2:
            finalista1 = p4
            finalista2 = p1
            eliminado_corrida = p2

    elif perdedor_bocatona == p4:
        tempo_p1 = int(input())
        tempo_p2 = int(input())
        tempo_p3 = int(input())
        if tempo_p2 <= tempo_p3 and tempo_p3 <= tempo_p1:
            finalista1 = p2
            finalista2 = p3
            eliminado_corrida = p1
        elif tempo_p3 <= tempo_p2 and tempo_p2 <= tempo_p1:
            finalista1 = p3
            finalista2 = p2
            eliminado_corrida = p1
        elif tempo_p2 <= tempo_p1 and tempo_p1 <= tempo_p3:
            finalista1 = p2
            finalista2 = p1
            eliminado_corrida = p3
        elif tempo_p3 <= tempo_p1 and tempo_p1 <= tempo_p2:
            finalista1 = p3
            finalista2 = p1
            eliminado_corrida = p2
        elif tempo_p1 <= tempo_p2 and tempo_p2 <= tempo_p3:
            finalista1 = p1
            finalista2 = p2
            eliminado_corrida = p3
        elif tempo_p1 <= tempo_p3 and tempo_p3 <= tempo_p2:
            finalista1 = p1
            finalista2 = p3 
            eliminado_corrida = p2
    print(f"{finalista1} levou a melhor na Corrida Volumosa!")
    print(f"{eliminado_corrida} não avançou para a próxima fase!")
    if (finalista1 == "Amy" and finalista2 == "Jake") or (finalista1 == "Jake" and finalista2 == "Amy"):
        ganhador = "Amy"
        print("Jake ficou com o 2º lugar!\nAmy VENCEU O JIMMY JABS!")
    else:
        ganhador = str(input()).capitalize()
        if ganhador == finalista1:
            print(f"{finalista2} ficou com o 2º lugar!\n{ganhador} VENCEU O JIMMY JABS!")
        else:
            print(f"{finalista1} ficou com o 2º lugar!\n{ganhador} VENCEU O JIMMY JABS!")
else:
    print("Jimmy Jab CANCELADO!")