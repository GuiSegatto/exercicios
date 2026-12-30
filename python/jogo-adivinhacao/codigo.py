'''OBJETIVO:

O jogo pronto precisa fazer isso:

- Sortear um número inteiro de 1 a 100 sem mostrá-lo.
- Dar ao jogador até 7 tentativas.
- A cada tentativa, ler o palpite e responder de forma clara se o número secreto é maior ou menor que o palpite.
- Se o jogador acertar, avisar que venceu e informar em quantas tentativas.
- Se as 7 tentativas acabarem, revelar o número secreto e avisar que perdeu.
- No final, perguntar se o jogador quer jogar de novo. Se quiser, começa outra partida com novo número e contador zerado; se não, encerra o programa.
- Nunca mostrar o número secreto antes da hora.
'''



# Jogo de adivinhação.
'''!!!!!!!! Observação:
 Esse desafio não foi realizado pensando em boas praticas, apenas iniciei, li um pouco da sintaxe e iniciei.'''

# Módulos Importados
import random

# Configuração inicial
show_sorted_number = True


## Usa módulo random para sortear um numero entre 1 e 100 (transformar em true ou false dps)

def randomize_a_number():
    sorted_number = random.randint(1,100)
    return sorted_number

def guess_a_number():
    guessed_number = input('Chute um número:  ')
    
    while guessed_number.isdecimal() == False:
        print('ERRO: Digite um número inteiro!!!!')
        guessed_number = input('Chute um número:  ')
    return guessed_number

def play_again():
    player_wants = input('Quer Jogar de novo? S = Sim [] N = Não:   ')
    if player_wants == 'N':
        return
    elif player_wants == 'S':
        game_start()
    else:
        print('ERRO: Digite apenas S ou N')
        play_again()


# Loop que cria a gameplay
def game_start():
    sorted_number = randomize_a_number()
    attempts = 0
    player_max_life = 7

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
            play_again()
            break

        if player_max_life == attempts:
            print(f'Você perdeu. O numero secreto era: {sorted_number}')
            play_again()
            break

game_start()