from calculadora import somar, subtrair, multiplicar, dividir

num1 = int(input('Informe o 1º número: '))
num2 = int(input('Informe o 2º número: '))

print(f'1 - soma: {somar(num1, num2)}')
print(f'2 - subtração: {subtrair(num1, num2)}')
print(f'3 - multiplicação: {multiplicar(num1, num2)}')
print(f'4 - divisão: {dividir(num1, num2)}')
