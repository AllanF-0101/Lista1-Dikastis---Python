x, operator, y = int(input()), str(input()), int(input())
print(x+y if operator == "+" else x-y if operator == "-" else x*y if operator == "*" else 
      x//y if operator == "/" and y!=0 else "Alerta! Alguém tentou usar um operador que não existe. Só um idiota faria isso. Provavelmente o Jim. Isso é claramente uma tentativa de sabotagem corporativa.")