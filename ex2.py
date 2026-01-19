#Você deve criar um script chamado utilizando_modulos.py que resolva as seguintes tarefas. O objetivo é entender como usar diferentes módulos internos em conjunto para automatizar pequenas rotinas. Requisitos: Módulo math Peça ao usuário um número inteiro e mostre: O fatorial desse número. A raiz quadrada desse número. Módulo random Crie uma lista com pelo menos 5 nomes e sorteie um deles para exibir na tela. Módulo datetime Mostre a data e a hora atuais. Mostre também apenas o ano atual. Módulo os Mostre qual é o diretório atual do script. Crie uma pasta chamada "resultado_modulos" dentro desse diretório. Organize o código em um único arquivo (utilizando_modulos.py) e utilize os módulos exatamente como visto em aula.

import math

n1 = int(input("Me passe um número: "))

result = print(f"O fatorial desse númerpo é: {math.factorial(n1)}")

ot = print(f"a raiz quadrada desse número é: {math.sqrt(n1)}" )


import random

gh = ['Cacau', 'João', 'Canabrava', 'Schopenhauer', 'Strombelete']

print(f'{random.choice(gh)}')

import datetime

print (f"Show me the exact time brom Brasilia: {datetime.datetime.now()}")
print(f"Show me the exact year we are: {datetime.datetime.now().strftime('%Y')}")



