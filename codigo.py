'''
O jogo pronto precisa fazer isso

- Sortear um número inteiro de 1 a 100 sem mostrá-lo.
- Dar ao jogador até 7 tentativas.
- A cada tentativa, ler o palpite e responder de forma clara se o número secreto é maior ou menor que o palpite.
- Se o jogador acertar, avisar que venceu e informar em quantas tentativas.
- Se as 7 tentativas acabarem, revelar o número secreto e avisar que perdeu.
- No final, perguntar se o jogador quer jogar de novo. Se quiser, começa outra partida com novo número e contador zerado; se não, encerra o programa.
- Nunca mostrar o número secreto antes da hora.
'''

'''
Não foi usado IA.
Não foi usado quick suggestion ou autocomplete de código.
Cada linha foi escrita e pensando por um humano.
'''

# Jogo de adivinhação.

# Módulos Importados
import random

# Configuração inicial
player_max_life = 7
attempts = 0
show_sorted_number = True

## Usa módulo random para sortear um numero entre 1 e 100 (transformar em true ou false dps)
sorted_number = random.randint(1,100)


def guess_a_number():
    guessed_number = input('Chute um número:  ')
    
    while guessed_number.isdecimal() == False:
        print('ERRO: Digite um número inteiro!!!!')
        guessed_number = input('Chute um número:  ')
    return guessed_number
        

def check_show_sorted_number():
    if show_sorted_number == True:
        print(' ')
        print(f'>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>> O numero é {sorted_number} <<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<')
        print('Desative essa opção no código')
    else:
        print('Jogo da Adivinhação')

# chama a função para ver se podemos ou não mostrar o número inicial
check_show_sorted_number()

# Loop que cria a gameplay
while player_max_life > attempts:
    guessed_number = int(guess_a_number())
    print(f'Você chutou {guessed_number}')

    if guessed_number > sorted_number:
        print('O número que você chutou é maior que o numero que eu pensei')
        attempts += 1
    elif guessed_number < sorted_number:
        print('O número que você chutou é menor que o numero que eu pensei')
        attempts += 1
    else:
        print(f'Parabéns, você venceu em {attempts + 1} tentativas')
        break
    if player_max_life == attempts:
        print('Você perdeu.')
        break