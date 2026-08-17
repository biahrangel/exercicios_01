
# Uma loja oferece 16% de desconto nas compras com valor superior a R$ 250.  
#Crie um algoritmo, que solicite o valor da compra e informe o valor a ser pago, após a aplicação do desconto, quando houver. 

valor_compra = float (input("qual é o valor da compra? R$"))

if valor_compra >= 250:
    desconto = valor_compra * 0.16
    valor_final = valor_compra - desconto 

    print (f"Valor da compra: R$ {valor_compra:.2f}")
    print (f"Desconto aplicado: R$ {desconto:.2f}")
    print (f"Valor final: R$ {valor_final:.2f}")

else:
    print (f"Valor da compra: R$ {valor_compra:.2f}")
    print ('Não possui desconto!')
