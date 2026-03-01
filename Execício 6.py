#Declarar as variáveis
x: int
y: int
aux: int

#Inicio
x = int(input("Digite o valor de x: "))
y = int(input("Digite o valor de y: "))
aux = x
x = y
y = aux
print("O valor de x é: ", x)
print("O valor de y é: ", y)   
#Fim
