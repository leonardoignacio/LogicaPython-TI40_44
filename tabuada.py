print("***TABUADA***")
numero = int(input("Informe o valor: "))
#para --> for | de 1 até 10 --> in range(1, 11):
for index in range(1, 11):
    print(f"{index} x {numero} = {index*numero}")
input()
print('***TABUADA COMPLETA DO 1 AO 10***')
for i in range(1, 11):
    print(f'***TABUADA COMPLETA DO {i}***')
    for ii in range(1,11):
        print(f"{ii} x {i} = {i*ii}")

