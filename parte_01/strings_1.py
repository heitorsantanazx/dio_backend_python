# upper (maiúsculo), lower (minúsculo), capitalize (primeira maiúscula), title (primeira letra de cada palavra maiúscula)
# strip (remove os espaços em branco da esquerda e da direita)
# lstrip (remove os espaços da esquerda)
# rstrip (remove os espaços da direita)
# split (divide a string em uma lista de palavras)
# center (centraliza a string em um campo de largura especificada)
# join (une uma lista de palavras em uma string, usando um separador)

'''
string = "PyTHonVersE SHOW"
print(string.upper())
print(string.lower())
print(string.capitalize())
print(string.title())
print()

string_dois = "   Hora do SHOW   "
print(string_dois + '.')
print(string_dois.strip() + '.')
print(string_dois.lstrip() + '.')
print(string_dois.rstrip() + '.')
print()

string_tres = "Maluco Show"
print("#####" + string_tres + "#####")
print()
print(string_tres.split())
print(string_tres.center(21, "#"))
print("_" .join(string_tres))
'''

inicio = "Cardapio do dia"
comida = "pizza", "hamburguer", "sorvete"

print(inicio.center(30, "-"))
print(comida[0].capitalize())
print(comida[1].capitalize())
print(comida[2].capitalize())
print(" - " .join(comida).title())