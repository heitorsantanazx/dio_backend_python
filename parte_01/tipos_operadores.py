# Operadores Aritméticos

print(1 +1) # Adição
print(2 - 1) # Subtração
print(2 * 2) # Multiplicação
print(4 / 2) # Divisão normal
print(5 // 2) # Divisão inteira
print(2 ** 3) # Exponenciação
print(5 % 2) # Módulo ou resto da divisão

print(20 + 5 * 2) # Ordem de precedência
print((20 + 5) * 2) # Ordem de precedência com parênteses

a = 10
b = 5

# Operadores de Comparação e Atribuição

print(a == b) # teste boolean
print(a != b) # teste boolean

preco = 200

print(preco)

preco = 200
preco += 50

print(preco)

# Operadores Lógicos

pizza = 30
hamburguer = 25
refrigerante = 8

print(pizza > hamburguer and pizza > refrigerante) # Operador AND
print(pizza > hamburguer or pizza > refrigerante) # Operador OR
print(not pizza > hamburguer) # Operador NOT

# Operadores de Identidade

restaurante = "Comedoria do Zé"
nome_local = restaurante
pizza, hamburguer, refrigerante = 30, 25, 8

print(restaurante is nome_local)
print(restaurante is not nome_local)

# Operadores de Associação

restaurante = "Comedoria do Zé"
cardapio = ["Pizza", "Hamburguer", "Refrigerante"]
preco = [30, 25, 8]

print("Pizza" in cardapio)
print("Sushi" in cardapio)
print("Sushi" not in cardapio)