#Declarar as variáveis
tempo = int
vel_media = int
distancia = int
litros = int

#Inicio
tempo = int(input("Digite o tempo gasto na viagem (em horas): "))
vel_media = int(input("Digite a velocidade média (em km/h): "))
distancia = tempo * vel_media
litros = distancia / 12
print("A quantidade de litros consumida é: ", litros)
#Fim