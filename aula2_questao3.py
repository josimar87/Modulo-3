#Q3
# Ler a idade do usuário
idade = int(input("Digite sua idade: "))

# Ler se o usuário já jogou pelo menos 3 jogos de tabuleiro
jogou_3_jogos = input("Já jogou pelo menos 3 jogos de tabuleiro? ").lower() == "true"

# Ler a quantidade de jogos vencidos
venceu_jogos = int(input("Quantos jogos já venceu? "))

# Verificar se o usuário está apto para ingressar no clube
apto = 16 <= idade <= 18 and jogou_3_jogos and venceu_jogos >= 1

# Imprimir o resultado
print(f"Apto para ingressar no clube de jogos de tabuleiro: {apto}")
