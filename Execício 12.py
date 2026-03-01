#Declarar as variáveis
ano_nasc: int
ano_atual: int
idade: int
idade17: int

#Inicio
ano_nasc = int(input("Digite o ano de nascimento: "))
ano_atual = int(input("Digite o ano atual: "))
idade = ano_atual - ano_nasc
idade17 =  idade + 17
print("Sua idade é: ", idade)
print("Sua idade daqui a 17 anos será: ", idade17)
#Fim

