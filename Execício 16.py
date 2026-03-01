#Declarar as variáveis
horas = int
valor_hora = float
percentual_desconto = float
depedentes = int
bruto = float
liquido = float
receber = float

#Inicio
horas = int(input("Digite o número de horas trabalhadas: "))
valor_hora = float(input("Digite o valor da hora trabalhada: "))
percentual_desconto = float(input("Digite o percentual de desconto: "))
depedentes = int(input("Digite o número de dependentes: "))
bruto = horas * valor_hora
liquido = bruto - (bruto * percentual_desconto / 100)
receber = liquido + (depedentes * 100)
print("O valor a receber é: R$ ", receber)
#Fim