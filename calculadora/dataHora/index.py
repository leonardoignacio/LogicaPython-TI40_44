from datetime import datetime
from calculoIdade import calcularIdade, diasVividos
print(datetime.now())
dtAtual = datetime.now()
print(type(dtAtual))

montarData = datetime(2026, 5, 23)
print(montarData)
print(type(montarData))
print(dtAtual.strftime('%d/%m/%Y %H:%M:%S'))

dtNasc = input('Informe a sua data de nascimento (Ex. 25/07/2000): ')
dtNasc = datetime.strptime(dtNasc, '%d/%m/%Y')
print(f'Você tem: {calcularIdade(dtNasc)} anos de idade.')
print(f'Você viveu {diasVividos(dtNasc)} dias!')
