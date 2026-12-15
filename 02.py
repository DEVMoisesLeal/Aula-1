# crie um algoritmo que leia 3 valores (dados de um triângulo)
# Determine se formam um triângulo, e se formar verifique
# Se é um equilátero, isóceles ou escaleno.
lado1 = int(input("Digite o primeiro lado "))
lado2 = int(input("Digite o segundo lado "))
lado3 = int(input("digite o terceiro lado "))

if lado1 + lado2 > lado3 and lado2 + lado3 > lado1 and lado1 + lado3 > lado2:
    if lado1 == lado2 and lado2 == lado3:
        print("É um triangulo Equilátero")
    elif lado1 == lado2 or lado2 == lado3 or lado1 == lado3:
        print("É um triangulo isósceles")
    else:
     print("É um escaleno")
else:
 print ("Não é um triangulo")
