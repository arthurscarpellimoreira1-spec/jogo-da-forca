import random
import os

palavras = ['Amarelo',
'Caminho',
'Estrela',
'Amizade',
'Coragem',
'Liberdade',
'Natureza',
'Esperança',
'Montanha',
'Fantasia',
'Caderno',
'Relógio',
'Sentido',
'Ventania',
'Desenho',
'Silêncio',
'Alegria',
'Mistério',
'Viagem',
'Verdade',
'Sabedoria',
'Lembrança',
'Distante',
'Floresta',
'Universo',
'Pássaro',
'Caminhar',
'Trabalho',
'Descanso',
'Beleza',
'Horizonte',
'Musical',
'Sincero',
'Desejos',
'Fortaleza',
'Brilhoso',
'Carinho',
'Cuidado',
'Sorriso']

palavra_sorteada = random.choice(palavras).upper()

letras_erradas = set()

mascara = []
fantasma = []
for letra in palavra_sorteada:
    mascara.append(letra)
    fantasma.append('_')
"""
print(f"A palavra sorteada tem {len(palavra_sorteada)} letras")
print(palavra_sorteada)
print(mascara)

for posicao in range(0, len(mascara)):
    print(mascara[posicao], end=" ")
"""

while True: 
    os.system('cls')
    print(f"\nAdvinhe qual é a palavra fantasma. Ela tem {len(palavra_sorteada)} letras.")
    print(f"Letras que voce ja usou: {letras_erradas}")
    print(f"ERROS: {len(letras_erradas)}/6")
    if(len(letras_erradas)) >= 6:
        print("Voce atingiu o limte máximo de tentativas permitidas, vai estudar!🤣😢")
        break
    for posicao in range(0, len(fantasma)):
        print(fantasma[posicao], end=" ")
    letra = input("\n\nQual letra você vai escolher? ").upper()
    
    if len(letra) > 1:
        print(f"Voce precisa digitar apenas 1 caracter alphabetico, {letra} é inválido")
        input("Tecle ENTER para continuar")
        continue
    
    if not letra.isalpha():
        print(f"Voce precisa digitar caracteres alphabeticos, {letra} é inválido")
        input("Tecle ENTER para continuar")
        continue

    encontrado = False
    for y in range(0, len(mascara)):
        if letra == mascara[y]:
            fantasma[y] = letra
            encontrado = True

    if encontrado == False:
        letras_erradas.add(letra)
       
    if mascara == fantasma:
        os.system('cls')
        if (len(letras_erradas)) == 0:
            print("Voce foi fantástico, voce errou 0 vezes! ⭐🥳🍀✅")
        if (len(letras_erradas)) == 1:
            print("Muito bem, voce errou 1 vez! ⭐🥳✅")
        if (len(letras_erradas)) == 2:
            print("Voce foi bem, voce errou 2 vezes! ⭐🥳")
        if (len(letras_erradas)) == 3:
            print("Voce ta na média, voce errou 3 vezes! ⭐")
        if (len(letras_erradas)) == 4:
            print("Voce deve ir estudar, voce errou 4 vezes!")
        if (len(letras_erradas)) == 5:
            print("Quase que voce perde, voce errou 5 vezes!❌")
        for posicao in range(0, len(fantasma)):
            print(fantasma[posicao], end="")
        break

    
    