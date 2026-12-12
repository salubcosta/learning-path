nome = input('Informe seu nome: ')
idade = int(input("Informe sua idade: "))
mensagem = input('Informe uma mensagem: ')
vivo = True if input('Você é professor? s/n: ') == 's' else False
altura = float(input('Informe altura (exemplo: 1.50): '))

multiplicador = 25

print('*'*multiplicador)
print('Valores das variáveis: ')
print(nome)
print(idade)
print(mensagem)
print(vivo)
print(altura)

print('*'*multiplicador)
print('Tipos das variáveis: ')
print(type(nome))
print(type(idade))
print(type(mensagem))
print(type(vivo))
print(type(altura))

