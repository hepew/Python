from random import randint
import pygame

cores = {'verde':'\033[32m',
         'vermelho':'\033[31m'}
print("\n"*2)
print("\033[1;35;40m=-=-"*34)
print("                                                      Advinhe o número!")
print("=-=-"*34)
print("\033[m")
numero = int(input("\033[1;35;40mEscolha um número(0-5)R:\033[m "))
maquina = randint(0,5)

if numero == maquina:
    pygame.init()
    pygame.mixer.music.load('acertou.mp3')
    pygame.mixer.music.play()
    print("{}VOCÊ GANHOU!{} Acertou o número que pensei!".format(cores['verde'], '\033[m'))
    while pygame.mixer.music.get_busy():
        pass
elif numero > 5 or numero <= -2:
    print("\033[1;35;40mNÚMERO INVÁLIDO, tente novamente.\033[m")
    pygame.init()
    pygame.mixer.music.load('avast.mp3')
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pass
elif numero == -1:
    print("\033[1;35;40m","-=-"*3,"EASTER EGG","-=-"*3,"\033[m")
    pygame.init()
    pygame.mixer.music.load('Error.mp3')
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pass
else:
    print("{}VOCÊ ERROU!{} O número que pensei foi {}{}{}, não {}{}{}".format(cores['vermelho'],'\033[m',cores['verde'],maquina,'\033[m',cores['vermelho'], numero,'\033[m'))
    pygame.init()
    pygame.mixer.music.load('errou.mp3')
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pass