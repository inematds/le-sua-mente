"""le-sua-mente — kit para a IA começar antes de você terminar de falar.

python3 -m mente antecipa "Abre a planilha de vendas e faz um gráfico"
python3 -m mente exemplos
python3 -m mente proximo [--historico exemplos/historico.txt]
python3 -m mente escuta --plano pro200 --minutos-dia 60 [--dias 5]
python3 -m mente cuidados
"""
import argparse
import os
import sys

from . import antecipa, dados, escuta, proximo

AQUI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HIST = os.path.join(AQUI, "exemplos", "historico.txt")


def cmd_antecipa(a):
    print(antecipa.texto_relatorio(antecipa.analisar(" ".join(a.pedido))))


def cmd_exemplos(a):
    print("O mesmo pedido, dito de dois jeitos (simulação a 150 palavras/min):\n")
    soma_a = soma_b = 0.0
    for i, (x, y) in enumerate(antecipa.comparar_pares(), 1):
        print(f"{i}. Jeito comum:  começa em {x['comeca_s']:>4} s de {x['fala_s']:>4} s"
              f"  (ganho {x['ganho_s']} s){'  · espera revisão' if x['espera_revisao'] else ''}")
        print(f"   \"{x['texto']}\"")
        print(f"   Jeito que antecipa: começa em {y['comeca_s']:>4} s de {y['fala_s']:>4} s"
              f"  (ganho {y['ganho_s']} s){'  · espera revisão' if y['espera_revisao'] else ''}")
        print(f"   \"{y['texto']}\"\n")
        soma_a += x["ganho_s"]
        soma_b += y["ganho_s"]
    print(f"Tempo ganho somado: jeito comum {soma_a:.1f} s · jeito que antecipa {soma_b:.1f} s")
    print("Regra: diga o PROGRAMA e a AÇÃO primeiro; o detalhe vem depois; a trava ('só rascunho') no começo.")


def cmd_proximo(a):
    pedidos = proximo.ler_historico(a.historico)
    r = proximo.avaliar(pedidos)
    print(f"Histórico: {r['pedidos']} pedidos · treino nos {r['treino']} primeiros · teste nos {r['teste']} seguintes")
    print(f"Acertou o próximo pedido de primeira: {r['acerto_1']} de {r['teste']} ({r['pct_1']}%)")
    print(f"Estava entre as 3 sugestões:          {r['acerto_3']} de {r['teste']} ({r['pct_3']}%)")
    print(f"Chutando sempre o pedido mais comum:   {r['chute']} de {r['teste']} ({r['pct_chute']}%)")
    sug = r["previsor"].sugerir(r["ultima"], 3)
    print(f"\nSeu último pedido foi '{r['ultima']}'. Próximo provável (Tab para aceitar):")
    for i, s in enumerate(sug, 1):
        print(f"  {i}. {s}")


def cmd_escuta(a):
    r = escuta.gasto(a.plano, a.minutos_dia, a.dias)
    print(f"Plano {r['plano']}: teto de {r['teto']} h/semana no Skydive (OpenAI, 14/12/2026)")
    print(f"Escuta + ações: {a.minutos_dia} min/dia × {a.dias} dias = {r['horas_semana']} h → {r['pct']}% do teto")
    if r["sobra"] < 0:
        print(f"Passa do teto em {-r['sobra']} h. Pare a escuta quando não estiver usando.")
    else:
        print(f"Sobra {r['sobra']} h. A escuta ligada sem tarefa também conta.")


def cmd_cuidados(a):
    for fase, itens in escuta.CUIDADOS.items():
        print(fase.upper())
        for i in itens:
            print(f"  [ ] {i}")


def main(argv=None):
    p = argparse.ArgumentParser(prog="python3 -m mente", description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("antecipa"); s.add_argument("pedido", nargs="+"); s.set_defaults(f=cmd_antecipa)
    s = sub.add_parser("exemplos"); s.set_defaults(f=cmd_exemplos)
    s = sub.add_parser("proximo"); s.add_argument("--historico", default=HIST); s.set_defaults(f=cmd_proximo)
    s = sub.add_parser("escuta"); s.add_argument("--plano", required=True, choices=sorted(dados.HORAS_SEMANA))
    s.add_argument("--minutos-dia", type=float, required=True); s.add_argument("--dias", type=int, default=5)
    s.set_defaults(f=cmd_escuta)
    s = sub.add_parser("cuidados"); s.set_defaults(f=cmd_cuidados)
    a = p.parse_args(argv)
    a.f(a)


if __name__ == "__main__":
    sys.exit(main())
