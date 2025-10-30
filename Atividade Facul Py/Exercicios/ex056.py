livros = int(input("Digite a quantidade de livros comprados no bimestre: "))

if livros == 0:
    pontos = 0
elif livros == 1:
    pontos = 5
elif livros == 2:
    pontos = 15
elif livros == 3:
    pontos = 30
else:
    pontos = 60

print(f"\nVocê ganhou {pontos} pontos.")


if 20 <= pontos <= 30:
    print("Você pode escolher entre: Uma Eco Bag OU uma Caneta personalizada.")
elif 35 <= pontos <= 60:
    print("Você pode escolher entre: Um Livro (até R$30,00) OU uma Luminária de cabeceira.")
elif pontos > 65:
    print("Você pode escolher entre: 2 Livros (até R$100,00) OU um Power bank.")
else:
    print("Você ainda não possui pontos suficientes para resgatar brindes.")
