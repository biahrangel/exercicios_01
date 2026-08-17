# Um motorista deseja verificar, se o seu carro apresenta um consumo econômico de combustível. 
# Crie um algoritmo que solicite a distância percorrida e a quantidade de combustível utilizada, 
# calcule o consumo do veículo e informe se o carro é econômico ou não. 
# Considere que um carro é considerado econômico quando percorre pelo menos 12 km com um litro de combustível. 

distancia_percorrida = float (input('Distancia percorrida: '))
combustivel = float (input('combustivel utilizado: '))
consumo = distancia_percorrida / combustivel

if consumo >= 12/1:
    print (f'o consumo do carro foi: {consumo} KM/L')
    print ('Parabens! seu carro é economico')

else:
    print (f'o consumo do carro foi: {consumo} KM/L')
    print ('Seu carro nao é economico')