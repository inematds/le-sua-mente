"""Prevê o seu próximo pedido a partir do seu histórico (a ideia do "Tab para aceitar").

Cada pedido vira uma INTENÇÃO curta: verbo + programa (ex.: "abre planilha").
O previsor conta, no seu histórico, o que veio depois de cada intenção (cadeia de Markov de 1 passo)
e sugere as mais prováveis. A nota é medida de verdade: treina na parte inicial do histórico e
testa nos pedidos seguintes, que ele nunca viu.
"""
from collections import Counter, defaultdict

from . import antecipa


def intencao(pedido):
    r = antecipa.analisar(pedido)
    verbo = r["verbo"] or "?"
    app = r["app"] or "?"
    return f"{verbo} {app}"


def ler_historico(caminho):
    with open(caminho, encoding="utf-8") as f:
        return [l.strip() for l in f if l.strip() and not l.startswith("#")]


class Previsor:
    def __init__(self):
        self.trans = defaultdict(Counter)
        self.geral = Counter()

    def treinar(self, intencoes):
        for a, b in zip(intencoes, intencoes[1:]):
            self.trans[a][b] += 1
            self.geral[b] += 1
        return self

    def sugerir(self, atual, n=3):
        c = self.trans.get(atual)
        base = [x for x, _ in c.most_common(n)] if c else []
        for x, _ in self.geral.most_common():
            if len(base) >= n:
                break
            if x not in base:
                base.append(x)
        return base


def avaliar(pedidos, fracao_treino=0.6):
    ints = [intencao(p) for p in pedidos]
    corte = max(2, int(len(ints) * fracao_treino))
    prev = Previsor().treinar(ints[:corte])
    top1 = top3 = total = 0
    # base de comparação: chutar sempre o pedido mais comum do treino
    mais_comum = Counter(ints[1:corte]).most_common(1)[0][0]
    chute = 0
    for a, b in zip(ints[corte - 1:-1], ints[corte:]):
        s = prev.sugerir(a, 3)
        total += 1
        top1 += bool(s) and s[0] == b
        top3 += b in s
        chute += b == mais_comum
    return {
        "pedidos": len(ints),
        "treino": corte,
        "teste": total,
        "acerto_1": top1,
        "acerto_3": top3,
        "chute": chute,
        "pct_1": round(100 * top1 / total, 1) if total else 0.0,
        "pct_3": round(100 * top3 / total, 1) if total else 0.0,
        "pct_chute": round(100 * chute / total, 1) if total else 0.0,
        "previsor": Previsor().treinar(ints),
        "ultima": ints[-1],
    }
