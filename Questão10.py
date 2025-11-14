quantidade_pessoas = int(input())
nome1 = ''
nome2 = ''
nome3 = ''
nome4 = ''
total_nomes = ''
quant_media_cervejas = 0
quant_total_cervejas = 0
frase_qtd = ''

if quantidade_pessoas == 0:
    quant_media_cervejas = int(input())
    quant_total_cervejas = quant_media_cervejas * 1
    lugar = "MacLaren’s Pub"
    print("Ted se iludiu de novo. Esse é o momento que ele mais precisa dos amigos dele…")
    print("Quantos dos amigos dele conseguirão ajudar dessa vez?")
    print()
    print(f"Relatório da situação de Ted:\nTed foi para o MacLaren’s… Olhe em volta, Ted, você está sozinho.\n- Quantidade de cervejas bebidas por Ted: {quant_total_cervejas} cervejas.")
else:
    if quantidade_pessoas == 1:
        nome1 = input().lower()
        total_nomes = nome1
    elif quantidade_pessoas == 2:
        nome1 = input().lower()
        nome2 = input().lower()
        total_nomes = nome1 + nome2
    elif quantidade_pessoas == 3:
        nome1 = input().lower()
        nome2 = input().lower()
        nome3 = input().lower()
        total_nomes = nome1 + nome2 + nome3
    elif quantidade_pessoas == 4:
        nome1 = input().lower()
        nome2 = input().lower()
        nome3 = input().lower()
        nome4 = input().lower()
        total_nomes = nome1 + nome2 + nome3 + nome4

    lugar = input()

    if lugar == "MacLaren’s Pub":
        quant_media_cervejas = int(input())

    quant_total_cervejas = (quantidade_pessoas+1) * quant_media_cervejas
    
    print("Ted se iludiu de novo. Esse é o momento que ele mais precisa dos amigos dele…")
    print("Quantos dos amigos dele conseguirão ajudar dessa vez?")
    print("Hora da lista dos amigos da vez!")


    if nome1 == 'barney':
        print("Barney foi voluntário dessa vez. Tenho certeza que ele vai conseguir transformar toda essa tristeza de Ted em um rolê Legen… espera por isso… DÁRIO.")
    elif nome1 == 'robin':
        print("Trompa azul na área! A repórter mais amada do Metro News 1 vai tentar ajudar. Tomara que ele não fique mais iludido ainda.")
    elif nome1 == 'marshall':
        print("O melhor amigo de Ted com certeza estaria com ele em um momento tão difícil. Marshall realmente sabe o valor da irmandade.")
    elif nome1 == 'lily':
        print('Lily adora fazer o papel da irmã mais velha. Com certeza ela irá consolar ele, mas só depois de dizer “Eu avisei”.')
    else:
        print(f"{nome1.capitalize()} vai encarar essa com Ted. Às vezes a gente encontra apoio de quem menos espera.")

    if nome2 == 'barney':
        print("Barney foi voluntário dessa vez. Tenho certeza que ele vai conseguir transformar toda essa tristeza de Ted em um rolê Legen… espera por isso… DÁRIO.")
    elif nome2 == 'robin':
        print("Trompa azul na área! A repórter mais amada do Metro News 1 vai tentar ajudar. Tomara que ele não fique mais iludido ainda.")
    elif nome2 == 'marshall':
        print("O melhor amigo de Ted com certeza estaria com ele em um momento tão difícil. Marshall realmente sabe o valor da irmandade.")
    elif nome2 == 'lily':
        print('Lily adora fazer o papel da irmã mais velha. Com certeza ela irá consolar ele, mas só depois de dizer “Eu avisei”.')
    else:
        if nome2 != '':
            print(f"{nome2.capitalize()} vai encarar essa com Ted. Às vezes a gente encontra apoio de quem menos espera.")


    if nome3 == 'barney':
        print("Barney foi voluntário dessa vez. Tenho certeza que ele vai conseguir transformar toda essa tristeza de Ted em um rolê Legen… espera por isso… DÁRIO.")
    elif nome3 == 'robin':
        print("Trompa azul na área! A repórter mais amada do Metro News 1 vai tentar ajudar. Tomara que ele não fique mais iludido ainda.")
    elif nome3 == 'marshall':
        print("O melhor amigo de Ted com certeza estaria com ele em um momento tão difícil. Marshall realmente sabe o valor da irmandade.")
    elif nome3 == 'lily':
        print('Lily adora fazer o papel da irmã mais velha. Com certeza ela irá consolar ele, mas só depois de dizer “Eu avisei”.')
    else:
        if nome3 != '':
            print(f"{nome3.capitalize()} vai encarar essa com Ted. Às vezes a gente encontra apoio de quem menos espera.")


    if nome4 == 'barney':
        print("Barney foi voluntário dessa vez. Tenho certeza que ele vai conseguir transformar toda essa tristeza de Ted em um rolê Legen… espera por isso… DÁRIO.")
    elif nome4 == 'robin':
        print("Trompa azul na área! A repórter mais amada do Metro News 1 vai tentar ajudar. Tomara que ele não fique mais iludido ainda.")
    elif nome4 == 'marshall':
        print("O melhor amigo de Ted com certeza estaria com ele em um momento tão difícil. Marshall realmente sabe o valor da irmandade.")
    elif nome4 == 'lily':
        print('Lily adora fazer o papel da irmã mais velha. Com certeza ela irá consolar ele, mas só depois de dizer “Eu avisei”.')
    else:
        if nome4 != '':
            print(f"{nome4.capitalize()} vai encarar essa com Ted. Às vezes a gente encontra apoio de quem menos espera.")

    
    if quantidade_pessoas == 2 and 'marshall' in total_nomes and 'lily' in total_nomes:
        print("Nada melhor que um casal para dar conselhos de relacionamento.")
    elif quantidade_pessoas == 2 and 'barney' in total_nomes and 'marshall' in total_nomes:
        print("Sem dúvida os melhores amigos de Ted. Mas tomara que Barney não queira implicar com Marshall sobre quem realmente é o melhor amigo dele.")
    elif quantidade_pessoas == 4 and 'barney' in total_nomes and 'robin' in total_nomes and 'marshall' in total_nomes and 'lily' in total_nomes:
        print('O quinteto estará reunido nessa jornada! É o momento perfeito pra brincar de “Você conhece o Ted?”.')

    if 'barney' in total_nomes and lugar == 'Arena de Laser Tag':
        print("Com certeza a Arena de Laser Tag foi escolhida por influência de Barney. Se arrume Ted, é hora de botar um terno, tomar um whisky e partir pra diversão.")
    if quantidade_pessoas == 1 and 'robin' in total_nomes:
        print("Acho que Ted e Robin vão sair em um date… Tomara que Ted não roube aquela trompa azul da parede de novo.")
    if lugar == 'MacLaren’s Pub' and ('barney' in total_nomes or 'robin' in total_nomes or 'marshall' in total_nomes or 'lily' in total_nomes):
        print("Não tem erro, né? Estar no MacLaren’s é como estar em casa.")
    if lugar == 'MacLaren’s Pub' and ('barney' not in total_nomes and 'robin' not in total_nomes and 'marshall' not in total_nomes and 'lily' not in total_nomes):
        print("Um lugar habitual, mas com uma galera diferente. Será estranho, mas Ted vai.")
    
    if quantidade_pessoas == 1:
        frase_qtd = "- Saideira de um pra um. Nada melhor do que uma pessoa pra ouvir seus problemas."
    elif quantidade_pessoas == 2:
        frase_qtd = "- Duas pessoas se compadeceram com a situação do pobre Ted."
    elif quantidade_pessoas == 3:
        frase_qtd = "- Três pessoas! Ted conseguiu se divertir bastante."
    elif quantidade_pessoas == 4:
        if 'barney' in total_nomes and 'robin' in total_nomes and 'marshall' in total_nomes and 'lily' in total_nomes:
            frase_qtd = "- O quinteto junto consegue resolver qualquer problema!"
        else:
            frase_qtd = "- Saiu um quinteto um pouco diferente do que a gente tá acostumado, mas no fim conseguiram deixar Ted alegre."

    #Relatório
    print()
    print(f"Relatório da situação de Ted:")
    if quantidade_pessoas == 1:
        print(f"- Ted foi consolado por: {nome1.capitalize()}.")
    elif quantidade_pessoas == 2:
        print(f"- Ted foi consolado por: {nome1.capitalize()} e {nome2.capitalize()}.")
    elif quantidade_pessoas == 3:
        print(f"- Ted foi consolado por: {nome1.capitalize()}, {nome2.capitalize()} e {nome3.capitalize()}.")
    elif quantidade_pessoas == 4:
        print(f"- Ted foi consolado por: {nome1.capitalize()}, {nome2.capitalize()}, {nome3.capitalize()} e {nome4.capitalize()}.")
    print(f"- O local de afogar as mágoas foi: {lugar}.")
    print(f"{frase_qtd}")
    if lugar == 'MacLaren’s Pub':
        print(f"- Quantidade de cervejas bebidas pelo grupo: {quant_total_cervejas} cervejas.")
    print("Pelo visto todo mundo já sabe como funciona a cabeça dele, né? Depois do rolê Ted conseguiu esfriar a cabeça e já tá pronto pra quebrar mais a cara. Quem será que serão os próximos a consolar o querido Ted Mosby?")

#Outputs iniciais