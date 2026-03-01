#Declarar as variáveis
a:int
b:int
c:int
delta:int
x1:int
x2:int 

#Inicio
a = int(input("Digite o valor de a: "))
b = int(input("Digite o valor de b: "))
c = int(input("Digite o valor de c: "))
delta = (b**2) - (4*a*c)
x1 = (-b + (delta**(1/2))) / (2*a)
x2 = (-b - (delta**(1/2))) / (2*a)
print("O valor de x1 é: ", x1)
print("O valor de x2 é: ", x2)
#Fim