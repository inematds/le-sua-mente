"""Simula a fala palavra por palavra e mostra quando a IA já pode começar.

Regra do simulador (a mesma ideia do anúncio: começar o 1º passo enquanto você ainda fala):
- o 1º passo fica claro quando a fala já disse UM programa e UM verbo;
- verbo seguro (abrir, procurar, escrever...) → a IA pode começar ali;
- verbo de risco (enviar, apagar, publicar, pagar...) → ela prepara, mas a ação final espera
  você terminar e revisar (a OpenAI diz que o Skydive pausa antes de enviar ou apagar);
- uma trava dita cedo ("sem enviar", "só rascunho") deixa adiantar tudo até o rascunho.
É um modelo simples de propósito: mostra o efeito da ORDEM das palavras, não imita o Skydive.
"""
import re
import unicodedata

from . import dados


def _norm(p):
    p = p.lower().strip(".,;:!?\"'()")
    return p


def _sem_acento(t):
    return "".join(c for c in unicodedata.normalize("NFD", t) if unicodedata.category(c) != "Mn")


def _indices_trava(ws):
    """Índices das palavras que fazem parte de uma trava ("sem enviar", "draft only")."""
    base = [_sem_acento(_norm(w)) for w in ws]
    fora = set()
    for trava in dados.TRAVAS:
        tw = [_sem_acento(x) for x in trava.split()]
        for i in range(len(base) - len(tw) + 1):
            if base[i:i + len(tw)] == tw:
                fora.update(range(i, i + len(tw)))
    return fora


def palavras(texto):
    return [w for w in re.split(r"\s+", texto.strip()) if w]


def analisar(texto, ppm=dados.PALAVRAS_POR_MINUTO):
    texto = texto.replace("\u2019", "'").replace("\u2018", "'")  # apóstrofo curvo copiado de página
    ws = palavras(texto)
    seg = 60.0 / ppm
    total = len(ws) * seg
    app = verbo = None
    i_app = i_verbo = None
    risco = None
    dentro_trava = _indices_trava(ws)
    for i, w in enumerate(ws):
        if i in dentro_trava:  # "sem enviar": o verbo proibido não é a ação do pedido
            continue
        n = _norm(w)
        if app is None and (n in dados.APPS or _sem_acento(n) in dados.APPS):
            app, i_app = n, i
        if verbo is None and (n in dados.VERBOS_SEGUROS or n in dados.VERBOS_ESPERA):
            verbo, i_verbo = n, i
        if risco is None and n in dados.VERBOS_ESPERA:
            risco = n
    baixo = _sem_acento(texto.lower())
    trava = None
    pos_trava = None
    for t in dados.TRAVAS:
        k = baixo.find(_sem_acento(t))
        if k >= 0 and (pos_trava is None or k < pos_trava):
            trava, pos_trava = t, k
    if app is None or verbo is None:
        inicio = total
        motivo = "a fala não diz o programa e a ação; a IA espera você terminar"
    else:
        i = max(i_app, i_verbo)
        inicio = (i + 1) * seg
        motivo = f"já sabe o programa ({app}) e a ação ({verbo}) na palavra {i + 1}"
    espera_final = risco is not None and trava is None
    return {
        "texto": texto,
        "palavras": len(ws),
        "fala_s": round(total, 1),
        "comeca_s": round(inicio, 1),
        "ganho_s": round(total - inicio, 1),
        "app": app,
        "verbo": verbo,
        "risco": risco,
        "trava": trava,
        "espera_revisao": espera_final,
        "motivo": motivo,
    }


def texto_relatorio(r):
    linhas = [
        f"Pedido: {r['texto']}",
        f"  {r['palavras']} palavras, {r['fala_s']} s de fala (150 palavras/min)",
        f"  A IA pode começar em {r['comeca_s']} s: {r['motivo']}",
        f"  Tempo ganho: {r['ganho_s']} s antes de você terminar de falar",
    ]
    if r["espera_revisao"]:
        linhas.append(f"  Atenção: '{r['risco']}' é ação de risco; a ação final espera você revisar."
                      " Diga a trava logo no começo para adiantar mais: 'só rascunho' / 'sem enviar'"
                      " (inglês: 'draft only' / 'don't send'; espanhol: 'solo un borrador' / 'sin enviar').")
    elif r["trava"]:
        linhas.append(f"  Trava dita: '{r['trava']}'. Dá para adiantar até o rascunho.")
    return "\n".join(linhas)


# Pares do mesmo pedido: o jeito comum × o jeito que deixa a IA começar cedo.
PARES = [
    ("Eu queria, se der, que você pegasse aqueles números de vendas do mês e fizesse um gráfico na planilha",
     "Abre a planilha de vendas do mês e faz um gráfico das vendas por semana"),
    ("Será que você consegue ver para mim quais são os voos mais baratos para Recife no fim de semana no navegador",
     "Abre o navegador e procura os voos mais baratos para Recife no fim de semana"),
    ("Responde o cliente dizendo que a entrega atrasa dois dias e pede desculpas, só rascunho no email",
     "Só rascunho: abre o email e escreve para o cliente que a entrega atrasa dois dias"),
    ("Daqueles arquivos antigos da pasta de downloads, os que tiverem mais de um ano, apaga",
     "Abre a pasta de downloads e lista os arquivos com mais de um ano, sem apagar"),
]


def comparar_pares(pares=PARES):
    out = []
    for comum, cedo in pares:
        a, b = analisar(comum), analisar(cedo)
        out.append((a, b))
    return out
