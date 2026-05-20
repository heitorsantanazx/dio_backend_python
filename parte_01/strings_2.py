# Estudo de Interpolação
# A interpolação é uma técnica de formatação de strings que permite inserir valores de variáveis dentro de uma string de forma mais legível e organizada.
# Primeiro método que é raramente usado no Python moderno, mas ainda sim é importante conhecer devido a códigos legados
'''

nome = 'Heitor'
idade = 30
profissao = 'desenvolvedor'
linguagem = 'Python'

print('Olá meu nome é %s, tenho %d anos, sou %s e programo em %s.' % (nome, idade, profissao, linguagem)) # s é string, d é inteiro, f é float

'''

# Segundo método, usando o format

'''
nome = 'Heitor'
idade = 30
profissao = 'desenvolvedor'
linguagem = 'Python'

print('Olá meu nome é {}, tenho {} anos, sou {} e programo em {}.'.format(nome, idade, profissao, linguagem)) # os {} são os placeholders para as variáveis
print('Olá meu nome é {3}, tenho {2} anos, sou {1} e programo em {0}.'.format(linguagem, profissao, idade, nome)) # os números dentro dos {} indicam a posição das variáveis no format
print('Olá meu nome é {nome}, tenho {idade} anos, sou {profissao} e programo em {linguagem}.'.format(nome=nome, idade=idade, profissao=profissao, linguagem=linguagem))

# usando o dicionário para passar as variáveis, onde as chaves do dicionário correspondem aos nomes dos placeholders
pessoa = {'nome': 'Heitor', 'idade': 30, 'profissao': 'desenvolvedor', 'linguagem': 'Python'}
print('Olá meu nome é {nome}, tenho {idade} anos, sou {profissao} e programo em {linguagem}.'.format(** pessoa))
'''

# Terceiro método, usando f-strings, mais viável e prático.

nome = 'Heitor'
idade = 30
profissao = 'desenvolvedor'
linguagem = 'Python'

print(f'Olá meu nome é {nome}, tenho {idade} anos, sou {profissao} e programo em {linguagem}.')
print()

pi = 3.14159
print(f'O valor de pi é aproximadamente {pi:.2f}') # o :.2f representa irá mostrar pi com 2 casas decimais