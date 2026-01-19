import operacoes

n1 = int(input("Digite o primeiro número: "))
n2 = int(input("Digite o segundo número: "))

print (f"O resultado da soma de {n1} e {n2} é {operacoes.somar(n1,n2)}")
print (f"O resultado da subtração de {n1} e {n2} é {operacoes.subtrair(n1,n2)}")
print (f"O resultado da raiz quadrada de {n1} é {operacoes.raiz_quadrada(n1):.2f}")
print (f"O resultado da raiz quadrada de {n2} é {operacoes.raiz_quadrada(n2):.2f}")