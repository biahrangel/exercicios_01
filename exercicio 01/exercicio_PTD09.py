# Uma instituição de ensino precisa calcular a média final dos alunos a partir de quatro notas.  
# Crie um algoritmo que solicite as quatro notas, calcule a média e informe, se o aluno foi aprovado ou reprovado. 
# Considere que a média para aprovação é 7. 

prova1 = float (input('Digite a nota da prova 1: '))
prova2 = float (input('Digite a nota da prova 2: '))
teste = float (input('Digite a nota do teste: '))
trabalho = float (input('Digite a nova do trabalho: '))

media = (prova1 + prova2 + teste + trabalho) / 4


if media >= 7:
    print(f'Nota final: {media:.2f}')
    print('O aluno foi aprovado.')

else: 
    print(f'Nota final: {media:.2f}')
    print('O aluno foi reprovado')