# Exemplo de For e Range
# (i, j) - i é o valor inicial, j é o valor final
'''
print("Tabuada de 2:")
for i in range(0, 22, 2): #(inicia, para, passa)
    print(i, end=" ") #imprimi os valores na mesma linha, separados por espaço

texto = input("Digite uma palavra, frase ou um texto: ")
VOGAIS = "AEIOU"

for letra in texto:
    if letra.upper() in VOGAIS:
        print(letra, end=" ")
else:
    print() #quebra de linha
    print("Fim do laço.")
'''
# Exemplo de While

opcao = -1

while opcao != 0:
    print("Menu de Opções:")
    print("1 - Pizza")
    print("2 - Hambúrguer")
    print("3 - Salada")
    print("0 - Sair")
    opcao = int(input("Escolha uma opção: "))

    if opcao == 1:
        print("Você escolheu Pizza.")
    elif opcao == 2:
        print("Você escolheu Hambúrguer.")
    elif opcao == 3:
        print("Você escolheu Salada.")
    elif opcao == 0:
        print("Saindo do programa...")
    else:
        print("Opção inválida.")
    break #Encerra o loop após a primeira iteração, mesmo que a opção seja diferente de 0.
print()
print("Programa encerrado.")