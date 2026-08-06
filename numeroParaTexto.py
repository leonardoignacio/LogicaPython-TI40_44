#numeros de zero a nove
unidades=("zero", "um", "dois","três","quatro","cinco", "seis", "sete", "oito", "nove")
dezenas=("dez", "onze","doze","treze","quatorze","quinze","dezesseis","dezessete","dezoito","dezenove")
razos = ("","", "vinte", "trinta", "quarenta", "cinquenta", "sessenta", "setenta", "oitenta", "noventa")

n=int(input("Informe o número "))

if n<10:
    ntexto = unidades[n]

elif n<20:
    ntexto=dezenas[n-10]

elif n<100:
   d = int(n/10) #parte inteira da divisão por 10
   u = n%10 # Apenas o resto da divisão por 10
   ntexto=razos[d]
   if u>0:
       ntexto = f" e {unidades[u]}" 
else:
    ntexto = f"Somente números de 0 a 99. O {n} é um número inválido."
print(ntexto)
