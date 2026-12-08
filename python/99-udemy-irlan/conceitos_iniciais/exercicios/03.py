# Crie um código onde o usuário deve digitar três notas escolares e calcular a média delas.

nota_1 = float(input("Digite a primeira nota: "))
nota_2 = float(input("Digite a segunda nota: "))
nota_3 = float(input("Digite a terceira nota: "))

media = (nota_1 + nota_2 + nota_3) / 3

print(f"A média das notas é: {media:.2f}")