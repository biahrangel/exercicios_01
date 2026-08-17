# Uma loja oferece desconto de 16% nas compras que atendam a pelo menos uma das condições: 
# valor superior a R$ 250 ou pagamento realizado pelo PIX. 
# Crie um algoritmo que solicite o valor da compra e a forma de pagamento e informe o valor final a pagar. 
# Considere que, quando uma dessas condições for atendida, o desconto deverá ser aplicado. Caso contrário
# o cliente deverá pagar o valor integral. 

valor_compra = float (input('Digite o valor da compra: R$ '))
forma_pagamento = (input('Forma de pagamento: '))



if valor_compra >= 250 or forma_pagamento == "PIX":
    desconto = valor_compra * 0.16
    valor_final = valor_compra - desconto
  


else:
    desconto = 0
    valor_final = valor_compra


print(f"desconto: R$ {desconto:.2f}")
print(f'valor final a pagar: R$ {valor_final:.2f}')

           





