import os
import time
import sys

frase_boasvida = "Bem Vindo a Arcade Games"

print(frase_boasvida.center(40))
print("Onde toda história dos Super Humanos nasceu!".center(40))
time.sleep(3)
os.system('cls')
print("Seja bem vindo forasteiro, eu me chamo Doctrine".center(40))
print("te acompanharei para você da os primeros passos aqui em arcade.".center(40))
print()
time.sleep(5)
os.system('cls')
print("Por favor, Me Informe seu nome.")
nome = input('Nome: ')
time.sleep(1)
os.system('cls')
idade = input(f'Qual sua idade {nome}? ')
os.system('cls')
idade = int(idade)

if idade <= 10:
    print(f'Opa, opa, opa, você está ainda muito jovem {nome} para se\n'
          ' aventurar guerreiro! volte daqui a alguns anos.')
    time.sleep(5)
    sys.exit()
elif idade >= 10 and idade <= 15:
    print(f'O Sangue sempre corre mais rapido nas veias dos Jovens')
    print(f'Vamos lá {nome}, vamos mostrar para eles quem será o mais forte desse mundo hahaha.')
else:
    print(f'Vamos lá {nome}, vamos mostrar que esses ossos velhos')
    print('Pode ser tão forte como um diamante')
time.sleep(5)
os.system('cls')
print('Antes de tudo, me prove que você é um humano')
print('e não um demônio disfarçado')
contador = 0
while True:
    pergunta = input('Qual a cor do cavalo branco de napoleão? ')
    pergunta = pergunta.lower()
    if pergunta != 'branco':
        print('VOCÊ VAI SER EXECUTADO HOJE SEU DEMÔNIO SORRATEIRO')
        contador += 1
        time.sleep(5)
        os.system('cls')
        if contador >= 2: 
            sys.exit()
    else:
        os.system('cls')
        break
print("Selecione sua classe")
print()
print('🏹 Arqueiro\n'
    'INT: 8\n'
    'FOR: 6\n'
    'Stamina: 10\n'
    'HP: 90\n'
    'VEL: 15\n'
    'DES): 14\n'
    'Estilo: rápido, focado em ataques à distância e precisão.')
print()
print('🗡️ Espadachim\n'
    'INT: 7\n'
    'FOR: 14\n'
    'Stamina: 12'
    'HP: 120\n'
    'VEL: 10\n'
    'DES: 9\n'
    'Estilo: equilibrado, bom corpo a corpo, resistência mediana.')
print()
print('🔮 Mago\n'
    'INT: 16\n'
    'FOR: 4\n'
    'Stamina: 8\n'
    'HP: 80\n'
    'VEL: 9\n'
    'DES: 7\n'
    'Estilo: frágil no físico, mas com grande poder mágico.')
print

classe = input('Escolha sua Classe: ')
classe = classe.lower()
time.sleep(1)
os.system('cls')
print(f'Você escolheu {classe.upper()}')
if classe == 'arqueiro':
    print('Ótimo, você escolheu uma boa classe\n'
    '🏹 Arqueiro\n'
    'INT: 8\n'
    'FOR: 6\n'
    'Stamina: 10\n'
    'HP: 90\n'
    'VEL: 15\n'
    'DES): 14\n'
    'Estilo: rápido, focado em ataques à distância e precisão.')
    print('{nome}, nós encontramos amanhã as 5:00 para comerçamos o treino inicial')
elif classe == 'espadachim':
    print('Ótimo, você escolheu uma boa classe\n'
    '🗡️ Espadachim\n'
    'INT: 7\n'
    'FOR: 14\n'
    'Stamina: 12'
    'HP: 120\n'
    'VEL: 10\n'
    'DES: 9\n'
    'Estilo: equilibrado, bom corpo a corpo, resistência mediana.')
    print('{nome}, nós encontramos amanhã as 5:00 para comerçamos o treino inicial')
elif classe == 'mago':
    print('Ótimo, você escolheu uma boa classe\n'
    '🔮 Mago\n'
    'INT: 16\n'
    'FOR: 4\n'
    'Stamina: 8\n'
    'HP: 80\n'
    'VEL: 9\n'
    'DES: 7\n'
    'Estilo: frágil no físico, mas com grande poder mágico.')
    print(f'{nome}, nós encontramos amanhã as 5:00 para comerçamos o treino inicial')