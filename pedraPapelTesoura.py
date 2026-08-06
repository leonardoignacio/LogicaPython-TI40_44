from os import system
import random
header = '''
***************************
* PEDRA - PAPEL - TESOURA *
***************************
      
'''
menu = '''
 ___________________
| FAÇA SUA JOGADA:  |
|                   |
|   1 - PEDRA       |
|   2 - PAPEL       |
|   3 - TESOURA     |
 -------------------
'''

jogadas= ('PEDRA 💎', 'PAPEL 🧻', 'TESOURA ✂️')
cpu = random.randint(0,2)
while True:
    system('cls')#Limpa a tela
    print(header)
    try:
        player = int(input(menu))-1
        if player >=0 and player<=2:
            break #Para o loop na hora
        continue # Retorna para o início do loop
    except:
        continue

mvJogar = """
 🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆
🏆Parabéns, você venceu!!!🏆
 🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆🏆
"""
mvCPU = """
 👺👺👺👺👺👺👺👺👺👺👺👺👺👺👺
👺 Deu red, a CPU venceu!!!! 👺
 👺👺👺👺👺👺👺👺👺👺👺👺👺👺👺
"""
mEmpate = """
 🤡🤡🤡🤡🤡🤡🤡🤡🤡🤡🤡🤡🤡🤡🤡🤡🤡🤡🤡
🤡 Você só perdeu tempo. Deu empate!!! 🤡
 🤡🤡🤡🤡🤡🤡🤡🤡🤡🤡🤡🤡🤡🤡🤡🤡🤡🤡🤡
"""
resultados = (
    (mEmpate, mvJogar, mvCPU),
    (mvCPU, mEmpate, mvJogar),
    (mvJogar, mvCPU, mEmpate)
)
print(f'Você escolheu {jogadas[player]}')
print(f'A CPU escolheu {jogadas[cpu]}')
print(resultados[cpu][player])
input()


