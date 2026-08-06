print("***Dias da Semana***")
nDia = input("Informe o nº do dia: ")
#escolha --> match | caso --> case
match nDia:
    case '1':
        dia = "Domingo"
    case '2':
        dia = "Segunda-feira"
    case '3':
        dia = "Terça-feira"
    case '4':
        dia = "Quarta-feira"
    case '5':
        dia = "Quinta-feira" 
    case '6':
        dia = "Sexta-feira"
    case '7':
        dia = "Sábado"
    case _: #outro caso
        dia = "Escolha inválida!"
print(dia)
