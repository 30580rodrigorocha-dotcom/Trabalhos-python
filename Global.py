



def CalcularRetangulo(comprimento, largura):
    area = comprimento * largura
    perimetro = 2 * (comprimento + largura)
    return area, perimetro


# Programa principal
comprimento = float(input("Introduza o comprimento do retângulo: "))
largura = float(input("Introduza o largura do retângulo: "))

area, perimetro = CalcularRetangulo(comprimento, largura)

print("Área do retângulo:", area)
print("Perimetro do retângulo:", perimetro)

def Media(a, b, c):
    return (a + b + c) / 3


# Programa principal
num1 = float(input("Introduza o primeiro número: "))
num2 = float(input("Introduza o segundo número: "))
num3 = float(input("Introduza o terceiro número: "))

resultado = Media(num1, num2, num3)

print("Média =", resultado)

#Rodrigo Rocha

def CalcularPrecoFinal(preco, desconto):
    valor_desconto = preco * desconto / 100
    preco_final = preco - valor_desconto
    return preco_final


# Programa principal
preco = float(input("Introduza o preço do produto: "))
desconto = float(input("Introduza a percentagem de desconto: "))

preco_final = CalcularPrecoFinal(preco, desconto)

print("O preço final do produto é:", round(preco_final, 2), "€")

#Rodrigo Rocha

def CalcularResultados(a, b):
    soma = a + b
    produto = a * b
    return soma, produto


# Programa principal
numero1 = int(input("Introduza o primeiro número: "))
numero2 = int(input("Introduza o segundo número: "))

soma, produto = CalcularResultados(numero1, numero2)

print("Soma:", soma)
print("Produto:", produto)


#Rodrigo Rocha

import os
os.system("cls") #limpar o ecrã

# Registar as classificações de 10 alunos
notas = []

for i in range(11):
    nota = float(input(f"Introduza a classificação do aluno {i}: "))
    notas.append(nota)


# Função para calcular a média da turma
def calcular_media(notas):
    return sum(notas) / len(notas)


# Função para contar classificações positivas (>= 10)
def contar_positivas(notas):
    return sum(1 for nota in notas if nota >= 10)


# Função para contar classificações Bom (14 a 17)
def contar_bons(notas):
    return sum(1 for nota in notas if 14 <= nota < 18)


# Função para contar classificações Excelente (18 a 20)
def contar_excelentes(notas):
    return sum(1 for nota in notas if 18 <= nota <= 20)


# Procedimento para apresentar o relatório
def mostrar_relatorio(notas):
    media = calcular_media(notas)
    positivas = contar_positivas(notas)
    negativas = len(notas) - positivas
    bons = contar_bons(notas)
    excelentes = contar_excelentes(notas)

    print("-------------------------:")
    print("Lista das classificações:", notas)
    print(f"A média da turma é: {media:.2f}")
    print(f"A maior classificação: {max(notas)}")
    print(f"A menor classificação: {min(notas)}")
    print(f"Número de classificações positivas: {positivas}")
    print(f"Número de classificações negativas: {negativas}")
    print(f"Número de alunos com classificação Bom: {bons}")
    print(f"Número de alunos com classificação Excelente: {excelentes}")


# Apresentar o relatório
mostrar_relatorio(notas)

# Identificação do aluno
print("Trabalho realizado por: [Rodrigo Rocha] - [22]")


import os
import random

os.system("cls")  # Limpar o ecrã

# Gerar automaticamente as classificações de 10 alunos
notas = []

for i in range(10):
    nota = random.randint(0, 20)
    notas.append(nota)


# Função para calcular a média da turma
def calcular_media(notas):
    return sum(notas) / len(notas)


# Função para contar classificações positivas (>= 10)
def contar_positivas(notas):
    return sum(1 for nota in notas if nota >= 10)


# Função para contar classificações Bom (14 a 17)
def contar_bons(notas):
    return sum(1 for nota in notas if 14 <= nota < 18)


# Função para contar classificações Excelente (18 a 20)
def contar_excelentes(notas):
    return sum(1 for nota in notas if 18 <= nota <= 20)


# Procedimento para apresentar o relatório
def mostrar_relatorio(notas):
    media = calcular_media(notas)
    positivas = contar_positivas(notas)
    negativas = len(notas) - positivas
    bons = contar_bons(notas)
    excelentes = contar_excelentes(notas)

    print("-------------------------")
    print("Lista das classificações:", notas)
    print(f"A média da turma é: {media:.2f}")
    print(f"A maior classificação: {max(notas)}")
    print(f"A menor classificação: {min(notas)}")
    print(f"Número de classificações positivas: {positivas}")
    print(f"Número de classificações negativas: {negativas}")
    print(f"Número de alunos com classificação Bom: {bons}")
    print(f"Número de alunos com classificação Excelente: {excelentes}")


# Apresentar o relatório
mostrar_relatorio(notas)

# Identificação do aluno
print("Trabalho realizado por: [Rodrigo Rocha] - [22]")

nome = input("Introduza o seu nome: ")
numero = input("Introduza o seu número de aluno:")


def calcular_media(notas):
    media = sum(notas) / len(notas)
    return media


def contar_positivas(notas):
    contador = 0

    for nota in notas:
        if nota >= 10:
            contador = contador + 1

    return contador


def contar_bons(notas):
    contador = 0

    for nota in notas:
        if nota >= 14 and nota <= 17:
            contador = contador + 1

    return contador


def contar_excelentes(notas):
    contador = 0

    for nota in notas:
        if nota >= 18 and nota <= 20:
            contador = contador + 1

    return contador


opcao = ""
while opcao != "0":
    print("\n======== MENU PRINCIPAL =========")
    print("1 - Classificações")
    print("2 - Matemática")
    print("0 - Sair") 
    opçao = input("Escolha uma opção: ")

    if opcao == "1":
        apresentar_classificacoes(notas)
    elif opçao == "2":
        executar_matematica ()
    elif opçao =="0":
        print("Até à próxima")
    else:
        print("Opçao inválida.")


