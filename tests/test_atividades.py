import re

from ex05_gerador_senha import gerador_senha
from ex05_gerador_senha import main as main_ex05


class TestGeradorSenha:
    def test_gerador_senha(self):
        padrao = r"^(?=.*[A-Z])(?=.*[a-z])(?=.*\d)(?=.*[@$!_%*#?&-])[A-Za-z\d@$!_%*#?&-]{12,}$"
        for _ in range(100):
            senha = gerador_senha()
            assert isinstance(senha, str)
            assert re.fullmatch(padrao, senha) is not None

    def test_gerador_senha_aleatoriedade(self):
        senhas_geradas = {gerador_senha() for _ in range(50)}
        # Se a função for realmente aleatória, todas as 50 senhas devem ser únicas
        assert len(senhas_geradas) == 50

    def test_main(self, capsys):
        # Removemos o ^ do início da senha e incluímos o prefixo literal no padrão
        # \s* permite que haja ou não um espaço após os dois-pontos
        padrao = r"^Senha gerada:\s*(?=.*[A-Z])(?=.*[a-z])(?=.*\d)(?=.*[@$!_%*#?&-])[A-Za-z\d@$!_%*#?&-]{12,}$"

        main_ex05()
        saida_capturada = capsys.readouterr().out.strip()

        assert re.fullmatch(padrao, saida_capturada) is not None


# Crie um programa que gere uma senha aleatória de 12 caracteres, contendo pelo menos uma letra maiúscula, uma minúscula, um número e um caractere especial. Exiba a senha gerada.
