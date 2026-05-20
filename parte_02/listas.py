# Aprofundando estudos em Listas
# Parte 01

frutas = ['uva', 'maçã', 'abacaxi', 'laranja']
print(frutas)
print(frutas[0]) # imprimi o primeiro elemento da lista
print(frutas[-1]) # imprimi o último elemento da lista

letras = list('python')
print(letras) # vai imprimir cada letra como um elemento da lista

numeros = list(range(10))
print(numeros) # vai imprimir os números de 0 a 9

numeros_pares = list(range(0, 22, 2))
print(numeros_pares) # imprimi de 0 a 20

carros = ['palio', 'honda', 'celta', 10000, 80000, 20000, True]
print(carros)
print()

# Lista aninhada
# Parte 02

matriz = [
    [1, 'a', 2],
    ['b', 3, 4],
    [5, 6, 'c']
]

print(matriz[0])
print(matriz[0][0])
print(matriz[0][-1])
print(matriz[-1][-1])
print()

# Lista usando slicing
# Parte 03

lista = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10 ]

print(lista[0:5])
print(lista[0:2])
print(lista[2:5])
print(lista[::-1])
print(lista[::2])
print(lista[::])

print()

nome = input('Digite o seu nome: ')

print(nome[::-1].upper())
print(nome[::-1].capitalize())
print()

# Lista usando for
# Parte 04

comidas = ['pizza', 'hamburguer', 'sorvete', 'cachorro-quente']

for comida in comidas:
    print(comida)
print()

# Função enumerate
# Parte 05

comidas = ['pizza', 'hamburguer', 'sorvete', 'cachorro-quente']

for indice, comida in enumerate(comidas):
    print(f'{indice}: {comida}')
print()

numero = [1, 20, 3, 40, 5, 108, 7, 80, 12, 15]
pares = []

for n in numero:
    if n % 2 == 0:
        pares.append(n) # adiciona o número par à lista de pares
print(numero)
print(pares)
print()

# List comprehension
# Parte 06

numero = [1, 20, 3, 40, 5, 108, 7, 80, 12, 15]
pares = [n for n in numero if n % 2 == 0] # cria uma nova lista com os números pares usando list comprehension
print(numero)
print(pares)
print()

numero = [1, 20, 3, 40, 5, 108, 7, 80, 12, 15]
dobro = [n * 2 for n in numero]
print(dobro)