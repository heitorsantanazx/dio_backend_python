# verificando se a palavra é um palíndromo ou não

palavra = input("Digite uma palavra: ")

if palavra == palavra[:: -1]: # lembrando que [início:fim:passo]
    print("É um palíndromo!")
else:
    print("Não é um palíndromo!")