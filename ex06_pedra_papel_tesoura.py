import random


def jokenpo(jogada):
    jogada = jogada.lower()
    jogadas_possiveis = ["pedra", "papel", "tesoura"]

    if jogada not in jogadas_possiveis:
        return "Opção invalida."

    jogada_cpu = random.choice(jogadas_possiveis)

    match jogada:
        case "pedra":
            if jogada_cpu == "tesoura":
                return "Computador escolheu tesoura.\nVocê venceu!\n"
            elif jogada_cpu == "papel":
                return "Computador escolheu papel.\nVocê perdeu!\n"
            else:
                return "Computador escolheu pedra.\nEmpate!\n"

        case "papel":
            if jogada_cpu == "pedra":
                return "Computador escolheu pedra.\nVocê venceu!\n"
            elif jogada_cpu == "tesoura":
                return "Computador escolheu tesoura.\nVocê perdeu!\n"
            else:
                return "Computador escolheu papel.\nEmpate!\n"

        case "tesoura":
            if jogada_cpu == "papel":
                return "Computador escolheu papel.\nVocê venceu!\n"
            elif jogada_cpu == "pedra":
                return "Computador escolheu pedra.\nVocê perdeu!\n"
            else:
                return "Computador escolheu tesoura.\nEmpate!\n"


def main():
    entrada = input("Escolha: pedra, papel ou tesoura? ")
    resultado = jokenpo(entrada)
    print(resultado)


if __name__ == "__main__":
    main()


# Pedra, papel e tesoura

# Lucas quer criar um jogo de pedra, papel e tesoura para jogar contra o computador. Ele precisa de um programa que permita ao usuário escolher uma opção e depois exiba o resultado da partida.

# Crie um programa que permita ao usuário escolher entre pedra, papel ou tesoura. O computador escolherá aleatoriamente uma opção. O programa deve exibir quem venceu a partida. Lembrando que:

#     Pedra ganha de Tesoura (Pedra quebra Tesoura);
#     Tesoura ganha de Papel (Tesoura corta Papel);
#     Papel ganha de Pedra (Papel cobre Pedra);
#     Se ambos escolherem a mesma opção, é um empate.

# Exemplo de entrada:

# Escolha: pedra, papel ou tesoura? papel

# Saída esperada:

# Computador escolheu: pedra
# Você venceu!

# Caso o computador vença:

# Computador escolheu: tesoura
# Você perdeu!

# Caso o computador escolha a mesma opção que você:

# Computador escolheu: papel
# Empate!
