# Crie um código onde o usuário deve inserir dois números e exiba a soma, subtração, multiplicação e divisão deles.

numero_1 = float(input("Informe um número: "))
numero_2 = float(input("Informe outro número: "))

print(f'A soma entre {numero_1} e {numero_2} é: {numero_1 + numero_2}')
print(f'A subtração entre {numero_1} e {numero_2} é: {numero_1 - numero_2}')
print(f'A multiplicação entre {numero_1} e {numero_2} é: {numero_1 * numero_2}')
print(f'A divisão entre {numero_1} e {numero_2} é: {(numero_1 / numero_2):.2f}')