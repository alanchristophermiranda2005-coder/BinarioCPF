numero = int(input("Informe o numero: "))

soma = 0

digito = numero % 10
soma= soma + digito * 2
numero = numero // 10

digito = numero % 10
soma = soma + digito* 3
numero = numero // 10