
while(True): #while = enquanto
    # print = escreval
    print("Conversor de Celsius para Fahrenheit")
    #input = leia
    tCelsius = input("Informe a temperatura em °C")
    tFahr = float(tCelsius) *1.8 +32
    print("A temperatura ", tCelsius, "°C em Fahrenheit é ", tFahr, "°F")
    parada = input("Digite X para finalizar ou qualquer tecla para continuar")

    if (parada=="x" or "X"): # if = se
        break
