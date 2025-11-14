nome_competidor1 = str(input())
pasteis_competidor1 = int(input())
nome_competidor2 = str(input())
pasteis_competidor2 = int(input())
nome_competidor3 = str(input())
pasteis_competidor3 = int(input())
nome_vencedor = ""
valor_maximo = max(pasteis_competidor1, pasteis_competidor2, pasteis_competidor3)


if nome_competidor1 == "Lineu" or nome_competidor2 == "Lineu" or nome_competidor3 == "Lineu":
  print("Lineu comeu um pastel com gosto estranho e usou sua autoridade na vigilancia sanitaria para acabar com a competição, Beiçola tá desolado!")

else:
  if pasteis_competidor1 == valor_maximo:
    nome_vencedor = nome_competidor1
    print(f"A(O) campeã(o) é {nome_vencedor}, com {pasteis_competidor1} pastéis consumidos!")
  elif pasteis_competidor2 == valor_maximo:
    nome_vencedor = nome_competidor2
    print(f"A(O) campeã(o) é {nome_vencedor}, com {pasteis_competidor2} pastéis consumidos!")
  elif pasteis_competidor3 == valor_maximo:
    nome_vencedor = nome_competidor3
    print(f"A(O) campeã(o) é {nome_vencedor}, com {pasteis_competidor3} pastéis consumidos!")
    
  if (nome_competidor1 == "Floriano" and pasteis_competidor1 != valor_maximo) or (nome_competidor2 == "Floriano" and pasteis_competidor2 != valor_maximo) or (nome_competidor3 == "Floriano" and pasteis_competidor3 != valor_maximo):
    print(f"Anos comendo pastel e perdeu justo para {nome_vencedor}, lastimável, Sr. Flor!")
    
  if nome_vencedor == "Agostinho" and valor_maximo > 100:
    print("Acho que o Agostinho deve ter escondido alguns pastéis na calça, pilantra!")
  elif nome_vencedor == "Agostinho" and 50 < valor_maximo < 100:  
    print("Agostinho madrugou no taxi e veio cheio de fome para a competição!")
    
    
