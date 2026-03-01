#Declarar as variáveis
comp: int
larg: int
alt: int
vol: int

#Inicio
comp = int(input("Digite o comprimento: "))
larg = int(input("Digite a largura: "))
alt = int(input("Digite a altura: "))
vol = comp * larg * alt
print("O volume é: ", vol)
#Fim