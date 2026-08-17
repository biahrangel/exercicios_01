# Uma calculadora precisa realizar diferentes operações com dois números. 
#Crie um algoritmo que solicite dois números ao usuário, calcule a soma, subtração, multiplicação, 
# divisão e o resto da divisão e imprima os resultados no final. 

numero1 = float (input('Digite um numero: '))
numero2 = float (input('Digite o segundo numero: '))

soma = numero1 + numero2
subtracao = numero1 - numero2
multiplicacao = numero1 * numero2
divisao = numero1 / numero2
resto = numero1 % numero2

print(f'soma: {soma}')
print(f'subtracao: {subtracao}')
print(f'multiplicacao: {multiplicacao}')
print(f'divisao: {divisao}')
print(f'resto da divisao: {resto}')


