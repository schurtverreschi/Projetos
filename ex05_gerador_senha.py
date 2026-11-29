import secrets
import string


def gerador_senha() -> str:
    senha = []

    letras_maiusculas = string.ascii_uppercase
    letras_minusculas = string.ascii_lowercase
    numeros = string.digits
    simbolos = "@$!_%*#?&-"

    todos_caracteres = letras_minusculas + letras_maiusculas + numeros + simbolos

    senha.append(secrets.choice(letras_maiusculas))
    senha.append(secrets.choice(letras_minusculas))
    senha.append(secrets.choice(numeros))
    senha.append(secrets.choice(simbolos))

    for _ in range(secrets.choice(range(8, 17))):
        senha.append(secrets.choice(todos_caracteres))

    secrets.SystemRandom().shuffle(senha)

    return "".join(senha)


def main():
    senha = gerador_senha()
    print(f"Senha gerada: {senha}")


if __name__ == "__main__":
    main()

# Gerador de senha segura

# Pedro está desenvolvendo um sistema de cadastro e precisa gerar senhas seguras para os usuários. Ele quer um programa que crie senhas aleatórias com letras maiúsculas, minúsculas, números e caracteres especiais.

# Crie um programa que gere uma senha aleatória de 12 caracteres, contendo pelo menos uma letra maiúscula, uma minúscula, um número e um caractere especial. Exiba a senha gerada.

# Saída esperada:

# Senha gerada: A1b@C3d$E5f&
