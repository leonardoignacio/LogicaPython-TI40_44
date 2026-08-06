from os import system

while True:
    system('cls')#Limpa a tela
    print("***Dias da Semana***")
    try:
        nDia = int(input("Informe o nº do dia(entre 1 e 7): "))
        if nDia >=1 and nDia<=7:
            break #Para o loop na hora
        continue # Retorna para o início do loop
    except:
        continue

diasSemana = ("Domingo", "Segunda-feira","Terça-feira","Quarta-feira","Quinta-feira","Sexta-feira", "Sábado")
print(diasSemana[nDia-1])



