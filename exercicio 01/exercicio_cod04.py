# Um banco permite que seus clientes realizem saques de até R$ 1.000, 
# desde que haja saldo suficiente na conta. 
# Crie um algoritmo que solicite o valor do saque, verifique se a operação pode ser realizada e atualize o saldo da conta. 
# O algoritmo deve informar o valor sacado e o saldo atual da conta.

valor_saque = float (input('Valor do saque: R$ '))
saldo = float (input('Valor do saldo: R$ '))
saldo_novo = saldo - valor_saque

if valor_saque <= 1000 and saldo >=1000:
    print ('Sua operacao pode ser realizada')
    print (f'Seu valor de saque foi: R$ {valor_saque:.2f}')
    print (f'Seu saldo novo é: {saldo_novo:.2f}')

else:
    print ('Sua operacao nao pode ser realizada')

