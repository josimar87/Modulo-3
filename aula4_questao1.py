#Módulo 3 - Condicionais

# Ler os dois números
num1 = int(input("Digite o primeiro número: "))
num2 = int(input("Digite o segundo número: "))

# Imprimir o resultado
print(f"A soma {num1 + num2} é {'par' if (num1 + num2) % 2 == 0 else 'ímpar'}.")