item_name = str(input()).upper()
item_value = float(input())
responsible = str(input()).upper()
event_type = str(input()).upper()

#Regras para Angela

if item_value > 100:    
    if responsible == "ANGELA":
        print("Compra Aprovada!")
        print("Apenas eu tenho discernimento para gastos desta magnitude.")
    else:
        print("Compra Reprovada!")
        print("Gasto excessivo e irresponsável! Onde está a disciplina fiscal?!")
elif item_value < 100 and responsible == "ANGELA":
    print("Compra Aprovada!")
    print("Compra feita por mim, obviamente dentro dos padrões de excelência.")

#Regras para Michael Scott
elif responsible == "MICHAEL":
    if item_name == "MÁGICA" or item_name == "FANTASIA":
      print("Compra Reprovada!")
      print("O Comitê não financia frivolidades e palhaçadas, Michael.")
    elif item_value > 60:
        print("Compra Aprovada com ressalvas!")
        if event_type == "NATAL":
          print("O espírito natalino de Michael é... excessivo. A nota será conferida.")
        elif event_type == "ANIVERSÁRIO":
          print("Michael nunca gasta tanto nos aniversários dos funcionários, deve ser o dele!")
    elif item_value > 0 and item_value <= 60:
        print("Compra Aprovada!")
        print("Uma compra surpreendentemente sensata vinda do Michael. Suspeito.")

#Regras para cada tipo de evento
elif event_type == "HALLOWEEN":
    if item_name == "ABÓBORA" and item_value > 0 and item_value <= 30:
        print("Compra Aprovada!")
        print("Uma abóbora de tamanho e custo razoáveis. Eficiente.")
    elif item_name == "ABÓBORA" and item_value > 30:
        print("Compra Aprovada com ressalvas!")
        print("Por que uma abóbora precisa ser tão cara? Extravagância.")
    else:
        print("Compra Aprovada com ressalvas!")
        print("Decoração de Halloween... Tenho certeza que Phyllis exagerou de novo.")
elif event_type == "ANIVERSÁRIO":
    if item_name == "BOLO" and (item_value > 0 and item_value <= 40):
        print("Compra Aprovada!")
        print("Um bolo modesto para celebrar mais um ano de produtividade, parabéns!")
    elif item_name == "SORVETE DE MENTA COM CHOCOLATE":
        print("Compra Reprovada!")
        print("Este sabor de sorvete é uma abominação e não entrará em meu evento.")
    else:
        print("Compra Aprovada!")
        print("Itens de aniversário devem ser práticos, não uma distração do trabalho.")
else:
  if item_value > 50:
      print("Compra Aprovada com ressalvas!")
      print("Está dentro do orçamento, mas não quer dizer que não vou verificar!")
  else:
      print("Compra Aprovada!")
      print("Esta compra não viola nenhum regulamento... por enquanto.")