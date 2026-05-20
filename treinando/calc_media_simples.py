# Calculando uma média simples
# nota_1 tem peso 3.5
# nota_2 tem peso 7.5

from decimal import Decimal

a = float(input())
b = float(input())

peso_total = 3.5 + 7.5

nota_a = a * 3.5
nota_b = b * 7.5


media = (nota_a + nota_b) / peso_total
media_arredonda = round(Decimal(media), 5)

print(f'MEDIA = {media_arredonda}')