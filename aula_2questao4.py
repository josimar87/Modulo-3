#Q4
# Ler a classe de personagem escolhida
classe = input("Escolha a classe (guerreiro, mago ou arqueiro): ").lower()

# Ler os pontos de força e magia
forca = int(input("Digite os pontos de força (de 1 a 20): "))
magia = int(input("Digite os pontos de magia (de 1 a 20): "))

# Verificar se os pontos de atributo são consistentes com a classe escolhida
if classe == "guerreiro":
    consistente = forca >= 15 and magia <= 10
elif classe == "mago":
    consistente = forca <= 10 and magia >= 15
elif classe == "arqueiro":
    consistente = 5 < forca <= 15 and 5 < magia <= 15
else:
    consistente = False
    print("Classe inválida")

# Imprimir o resultado
if classe in ["guerreiro", "mago", "arqueiro"]:
    print(f"Pontos de atributo consistentes com a classe escolhida: {consistente}")
    