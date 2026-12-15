"""Escuta ligada também gasta: quanto da franquia semanal vai embora, e os cuidados."""
from . import dados


def gasto(plano, minutos_dia, dias=5):
    if plano not in dados.HORAS_SEMANA:
        raise ValueError(f"plano desconhecido: {plano} (use {', '.join(dados.HORAS_SEMANA)})")
    horas = minutos_dia * dias / 60.0
    teto = dados.HORAS_SEMANA[plano]
    return {
        "plano": plano,
        "horas_semana": round(horas, 2),
        "teto": teto,
        "pct": round(100 * horas / teto, 1),
        "sobra": round(teto - horas, 2),
    }


CUIDADOS = {
    "antes": [
        "Feche o que é pessoal (banco, e-mail privado, conversas): a IA vê a tela inteira, ao vivo.",
        "Diga a trava no começo do pedido: 'só rascunho', 'sem enviar', 'sem apagar'.",
        "Comece pelo programa e pela ação: 'Abre a planilha e...'. É isso que deixa ela começar cedo.",
    ],
    "durante": [
        "Fique olhando. Mexer o mouse retoma o controle na hora (o seu comando vem antes do dela).",
        "Esc duas vezes para tudo.",
        "Enviar mensagem e apagar arquivo: ela pausa e pede a sua revisão. Leia antes de confirmar.",
    ],
    "depois": [
        "Pare a escuta quando terminar: ouvindo, ela gasta a franquia mesmo sem tarefa.",
        "Se notar movimento na tela sem você ter pedido nada, pare a sessão e veja o que ela fazia.",
        "Confira o que foi feito (arquivos, abas abertas, rascunhos) antes de seguir.",
    ],
}
