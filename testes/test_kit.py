import io
import os
import unittest
from contextlib import redirect_stdout

from mente import antecipa, escuta, proximo
from mente.__main__ import HIST, main


class TestAntecipa(unittest.TestCase):
    def test_programa_e_acao_primeiro_comeca_cedo(self):
        r = antecipa.analisar("Abre a planilha de vendas do mês e faz um gráfico das vendas por semana")
        self.assertEqual(r["app"], "planilha")
        self.assertEqual(r["verbo"], "abre")
        self.assertAlmostEqual(r["comeca_s"], 1.2)
        self.assertGreater(r["ganho_s"], 4)

    def test_sem_programa_espera_o_fim(self):
        r = antecipa.analisar("Será que você consegue ver isso para mim agora")
        self.assertEqual(r["comeca_s"], r["fala_s"])
        self.assertEqual(r["ganho_s"], 0)

    def test_risco_sem_trava_espera_revisao(self):
        r = antecipa.analisar("Abre o email e manda para o cliente o orçamento")
        self.assertEqual(r["risco"], "manda")
        self.assertTrue(r["espera_revisao"])

    def test_trava_libera_rascunho(self):
        r = antecipa.analisar("Só rascunho: abre o email e responde o cliente")
        self.assertFalse(r["espera_revisao"])
        self.assertIn(r["trava"], ("so rascunho", "só rascunho"))

    def test_pares_o_jeito_novo_sempre_ganha(self):
        for comum, cedo in antecipa.comparar_pares():
            self.assertGreater(cedo["ganho_s"], comum["ganho_s"])


class TestOutrasLinguas(unittest.TestCase):
    def test_ingles(self):
        r = antecipa.analisar("Open the spreadsheet with the sales data and make a chart by week")
        self.assertEqual((r["app"], r["verbo"], r["comeca_s"]), ("spreadsheet", "open", 1.2))
        self.assertTrue(antecipa.analisar("Send the email to the customer")["espera_revisao"])
        self.assertFalse(antecipa.analisar("Draft only: open the email and reply")["espera_revisao"])
        self.assertFalse(antecipa.analisar("Don\u2019t send: open the email and reply")["espera_revisao"])

    def test_espanhol(self):
        r = antecipa.analisar("Abre la hoja de cálculo de ventas y haz un gráfico por semana")
        self.assertEqual((r["app"], r["comeca_s"]), ("hoja", 1.2))
        self.assertTrue(antecipa.analisar("Escribe un correo al cliente y envíalo")["espera_revisao"])
        self.assertFalse(antecipa.analisar("Solo borrador: abre el correo y responde")["espera_revisao"])
        self.assertFalse(antecipa.analisar("Solo un borrador: escribe un correo al cliente y envíalo")["espera_revisao"])

    def test_verbo_da_trava_nao_conta(self):
        r = antecipa.analisar("Sin enviar: abre el correo y escribe al cliente")
        self.assertEqual(r["verbo"], "abre")
        self.assertEqual(antecipa.analisar("Sem enviar, abre o email e escreve")["verbo"], "abre")


class TestProximo(unittest.TestCase):
    def test_intencao(self):
        self.assertEqual(proximo.intencao("Abre o email e lista as mensagens"), "abre email")

    def test_previsor_bate_o_chute_no_exemplo(self):
        r = proximo.avaliar(proximo.ler_historico(HIST))
        self.assertEqual(r["pedidos"], 50)
        self.assertEqual(r["teste"], 20)
        self.assertEqual(r["acerto_1"], 16)
        self.assertGreater(r["pct_1"], r["pct_chute"])

    def test_sugere_tres(self):
        p = proximo.Previsor().treinar(["a", "b", "a", "b", "a", "c"])
        self.assertEqual(p.sugerir("a", 3)[0], "b")
        self.assertEqual(len(p.sugerir("zzz", 3)), 3)


class TestEscuta(unittest.TestCase):
    def test_gasto(self):
        r = escuta.gasto("pro200", 90, 5)
        self.assertEqual(r["horas_semana"], 7.5)
        self.assertEqual(r["pct"], 75.0)

    def test_plano_invalido(self):
        with self.assertRaises(ValueError):
            escuta.gasto("gratis", 10)


class TestCLI(unittest.TestCase):
    def rodar(self, *args):
        buf = io.StringIO()
        with redirect_stdout(buf):
            main(list(args))
        return buf.getvalue()

    def test_comandos(self):
        self.assertIn("19.2 s", self.rodar("exemplos"))
        self.assertIn("16 de 20", self.rodar("proximo"))
        self.assertIn("75.0%", self.rodar("escuta", "--plano", "pro200", "--minutos-dia", "90"))
        self.assertIn("Esc duas vezes", self.rodar("cuidados"))
        self.assertIn("Tempo ganho", self.rodar("antecipa", "Abre", "a", "planilha"))


if __name__ == "__main__":
    unittest.main()
