casos = int(input())
dias = int(input())
Assistências_em_casos = int(input())
Operações_em_campo = int(input())
Operação_especial = str(input()).lower()
operacao_especial_boolean = False

pontuação_final = (casos * 2) + (Assistências_em_casos * 1.5) + (Operações_em_campo * 0.5)
media_casos = float(casos / dias)

if Operação_especial == "sim":
    operacao_especial_boolean = True
    Tipo_operação_especial = str(input()).lower()

Localização = str(input()).lower()

if operacao_especial_boolean == True:
    if Tipo_operação_especial == "infiltração":
      pontuação_final = pontuação_final * 1.5
    elif Tipo_operação_especial == "escuta":
      pontuação_final = pontuação_final * 1.3
    elif Tipo_operação_especial == "invasão":
      pontuação_final = pontuação_final * 1.2
    else:
      pontuação_final = pontuação_final * 1.1

#1°Requisito

if Localização != "manhattan" and Localização != "brooklyn":
    print("Os casos não são nas áreas designadas por Holt. Peralta está desclassificado!")
else:
    print("Pelo menos nos bairros corretos Jake está!")
    #2°Requisito
    if casos >= 20:
        print("Detetive Peralta bateu o mínimo de casos, ele ainda está dentro da competição.")
        #3°Requisito
        if media_casos >= 0.5:
            print("Parece que Jake é bem consistente na sua média diária de casos.")
            #4°Requisito
            if Assistências_em_casos >= 5:
                print("Peralta ajudou bastante outros detetives, ele ainda está na competição!")
                #5°Requisito
                if Operações_em_campo >= 20:
                    print("Jake ainda sobrevive por sua participação em campo, será que ele vai levar pra casa o prêmio?")
                    if operacao_especial_boolean:
                        print("Minha nossa! Jake Peralta é realmente um detetive diferenciado.")
                    else:
                        print("Para que operação especial quando se tem números, não é?")
                    if pontuação_final >= 70:
                        print("Jake é candidato forte ao prêmio. Será que Holt vai premiá-lo?")
                    elif pontuação_final >= 40 and pontuação_final < 70:
                        print("Muito bem! Mas ainda é incerto se vai ser suficiente para ganhar o prêmio.")
                    else:
                        print("Muito difícil de Jake ganhar o prêmio.")
                    
                else:
                    print("Peralta precisa sair mais da delegacia, está faltando ação em campo!")
            else:
                print("Desclassificado! Jake precisa ajudar mais os companheiros.")
        else:
            print("A média diária de casos tá muito baixa, Peralta foi desclassificado.")
    else:
        print("Vishh, Jake já foi eliminado por não ter o mínimo de casos necessários.")



#Pontuação

