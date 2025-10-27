import pygame
import random
from palavras import lista_palavras


def display_enforcamento(tentativas):
    estagios = [
        """
           ------
           |    |
                |
                |
                |
                |
        =========
        """,
        """
           ------
           |    |
           O    |
                |
                |
                |
        =========
        """,
        """
           ------
           |    |
           O    |
           |    |
                |
                |
        =========
        """,
        """
           ------
           |    |
           O    |
          /|    |
                |
                |
        =========
        """,
        """
           ------
           |    |
           O    |
          /|\\   |
                |
                |
        =========
        """,
        """
           ------
           |    |
           O    |
          /|\\   |
          /     |
                |
        =========
        """,
        """
           ------
           |    |
           O    |
          /|\\   |
          / \\   |
                |
        =========
        """
    ]
    print(estagios[tentativas])

# Função principal do jogo
def jogar():
    print("====================================")
    print("     🎯 Bem-vindo ao Jogo da Forca! ")
    print("====================================")

    # Escolhe uma palavra aleatória da lista
    palavra = random.choice(lista_palavras).upper()
    letras_descobertas = ["_" for _ in palavra]

    tentativas = 0
    tentativas_max = 6  # quantidade máxima de erros permitida
    letras_tentadas = []

    # Loop principal do jogo
    while tentativas < tentativas_max and "_" in letras_descobertas:
        print("\nPalavra:", " ".join(letras_descobertas))
        print(f"Tentativas restantes: {tentativas_max - tentativas}")
        print("Letras tentadas:", ", ".join(letras_tentadas))
        display_enforcamento(tentativas)

        chute = input("\nDigite uma letra: ").upper()

        # Verifica se a entrada é válida
        if len(chute) != 1 or not chute.isalpha():
            print("⚠️  Digite apenas uma letra!")
            continue

        if chute in letras_tentadas:
            print("⚠️  Você já tentou essa letra.")
            continue

        letras_tentadas.append(chute)

        # Verifica se acertou
        if chute in palavra:
            print("✅ Boa! Você acertou uma letra!")
            for i, letra in enumerate(palavra):
                if letra == chute:
                    letras_descobertas[i] = chute
        else:
            print("❌ Letra incorreta!")
            tentativas += 1

    # Fim do jogo
    display_enforcamento(tentativas)
    if "_" not in letras_descobertas:
        print(f"\n🎉 Parabéns! Você adivinhou a palavra: {palavra}")
    else:
        print(f"\n💀 Você perdeu! A palavra era: {palavra}")

# Execução principal
if __name__ == "__main__":
    jogar()
