# Estudando If, Elif e Else

'''
print('Bem-vindo ao a Comedoria do seu Zé!')
print('Cardápio do dia: \npizza = 30 \nhamburguer = 22')

dinheiro = int(input('Quanto você irá gastar? '))

if dinheiro >= 30:
    print('Temos dinheiro suficiente, hora de pizza.')
elif dinheiro >= 22 and dinheiro <= 29:
    print('O dinheiro só para hamburguer desta vez.')
else:
    print('Vai ter que dormir de barriga cheia de água.')

print('Obrigado por visitar a Comedoria do seu Zé!')
'''
#Estrutura Condicional Aninhada
'''
print('Bem-vindo ao Restaurante do seu Zé!')
print('Cardápio do dia: \nParmegiana de Carne = 45 \nParmegiana de Frango = 40 '
'\nPizza = 30 \nX-Burguer = 22 \nSalada = 15 ')
print(' ')

dinheiro = int(input('Quanto você irá gastar? '))

if dinheiro >= 15:
    
    if dinheiro >= 40:
        print('Você pode optar por Parmegiana de Carne ou Frango.')
    
    else:
        if dinheiro <= 30:
            print('Você pode optar por Pizza ou X-Burguer ou Salada.')
        else:
            print('Tente as outras opções.')

else:
    print('Você não tem dinheiro suficiente para nenhuma opção.')

print(' ')
print('Obrigado por visitar o Restaurante do seu Zé!')
'''

# If intinerário

saldo = 1000
saque = 500

status = "Sucesso" if saldo >= saque else "Falha"

print(status)