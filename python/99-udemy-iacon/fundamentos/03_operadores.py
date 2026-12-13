num1 = 10
num2 = 2

# operadores aritméticos
print(num1 + num2)
print(num1 - num2)
print(num1 * num2)
print(num1 / num2)
print(num1 // num2)
print(num1 % num2)
print(num1 ** num2)

# desconto de 10% em cima de algum valor
valor = int(input('Informe um valor: '))
desconto = int(input('Informe a porcentagem de desconto: '))

valor_atualizado = valor - (valor * (desconto / 100))

print("*"*25) # apenas um separador

print(f'Valor informado: R$ {valor:.2f}')
print(f'Percentual de desconto: {desconto}%')
print(f'Valor total: R$ {valor_atualizado:.2f}')

print("*"*25) # apenas um separador

# mini desafio: calcular quantos dias um produto duraria se 
# a pessoa usar X porções por dia

total_porcoes = int(input('Informe a quantidade de porções possui X produto: '))
porcao = int(input('Informe quantas porções você pretende consumir no dia: '))
quantidade_dias = total_porcoes/porcao

print(f'Produto tem {total_porcoes} porções.'
      f'Consumindo {porcao} porções por dia, o produto durará {quantidade_dias} dias.')
