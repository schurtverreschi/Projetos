import pytest

from ex06_pedra_papel_tesoura import jokenpo
from ex06_pedra_papel_tesoura import main as main_ex06


class TestEx06PedraPapelTesoura:
    @pytest.mark.parametrize(
        "texto,resposta",
        [
            ("pedra", "Computador escolheu"),
            ("papel", "Computador escolheu"),
            ("tesoura", "Computador escolheu"),
            ("Pedra", "Computador escolheu"),
            ("Papel", "Computador escolheu"),
            ("Tesoura", "Computador escolheu"),
            ("abacaxi", "Opção invalida."),
        ],
    )
    def test_jokenpo(self, texto, resposta):
        assert resposta in jokenpo(texto)

    @pytest.mark.parametrize(
        "texto,resposta",
        [
            (123, AttributeError),
            (None, AttributeError),
        ],
    )
    def test_jokenpo_erro(self, texto, resposta):
        with pytest.raises(resposta):
            jokenpo(texto)

    @pytest.mark.parametrize(
        "entrada,resposta",
        [
            ("pedra", "Computador escolheu"),
            ("papel", "Computador escolheu"),
            ("tesoura", "Computador escolheu"),
            ("Pedra", "Computador escolheu"),
            ("Papel", "Computador escolheu"),
            ("Tesoura", "Computador escolheu"),
            ("abacaxi", "Opção invalida."),
        ],
    )
    def test_main(self, monkeypatch, capsys, entrada, resposta):
        monkeypatch.setattr("builtins.input", lambda _: entrada)
        main_ex06()
        saida_capturada = capsys.readouterr().out.strip()
        assert resposta in saida_capturada
