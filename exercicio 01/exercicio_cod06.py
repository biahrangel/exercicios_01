# Uma empresa oferece um bônus aos funcionários de acordo com o valor de suas vendas no mês. 
# Crie um algoritmo que receba o salário e o valor das vendas e calcule o salário final considerando o bônus. 
# Quando o valor das vendas for superior a R$ 1.000, o funcionário receberá um bônus de R$ 100. 
# # Caso contrário, receberá um bônus de R$ 20. 
# Ao final, informe o salário inicial, o bônus recebido e o salário final.

salario = float (input('Digite seu salario: R$ '))
Valor_vendas = float (input('Digite o valor das vendas: R$'))
bonus1 = 100
bonus2 = 20


if Valor_vendas >= 1000:
    valor_total = salario + bonus1
    print(f'salario inicial: R$ {salario:.2f}')
    print(f"bonus recebido: R$ {bonus1:.2f}")
    print(f'valor total: R$ {valor_total:.2f}')

else:
    valor_total2 = salario + bonus2
    print(f'salario inicial: R$ {salario:.2f}')
    print(f"bonus recebido: R$ {bonus2:.2f}")
    print(f'valor total: R$ {valor_total2:.2f}')