# PLAYBOOK — da pasta vazia ao kit Lê sua mente funcionando

Este é o manual para construir o kit do zero, com a sua IA (Claude Code ou Codex) ou à mão. Ao final você tem as 3 peças rodando e 11 testes passando.

## 0. O que vamos construir

```
fala do pedido ──► [medidor]  ──► "a IA pode começar na palavra 3 (1,2 s); ganho 4,8 s"
                                   + alerta se houver ação de risco sem trava
lista de pedidos ─► [previsor] ──► 3 sugestões do próximo pedido + nota medida (treino × teste)
plano + minutos ──► [escuta]   ──► % da franquia semanal + 9 cuidados
```

## 1. Árvore de pastas

```
le-sua-mente/
├── mente/
│   ├── __init__.py
│   ├── __main__.py     # linha de comando: antecipa, exemplos, proximo, escuta, cuidados
│   ├── dados.py        # números com fonte + listas de palavras
│   ├── antecipa.py     # medidor de antecipação
│   ├── proximo.py      # previsor do próximo pedido
│   └── escuta.py       # conta da franquia + cuidados
├── exemplos/historico.txt   # 50 pedidos de exemplo (inventados)
└── testes/{__init__.py,test_kit.py}
```

```bash
mkdir -p le-sua-mente/{mente,exemplos,testes} && cd le-sua-mente
touch mente/__init__.py testes/__init__.py
git init -b main
```

## 2. `mente/dados.py` — os números e as listas

- `PALAVRAS_POR_MINUTO = 150` (fala calma em português).
- `HORAS_SEMANA`: `pro100` 5, `pro200` 10, `pro500` 25, `pro500-fastest` 2,7, `business-premium` 5 (OpenAI, "Meet Skydive", 14/12/2026).
- `APPS`: programas que a fala nomeia (planilha, email, navegador, calendário, pasta, canva…).
- `VERBOS_SEGUROS`: abrir, procurar, ler, listar, criar, escrever, montar, organizar… (dá para adiantar).
- `VERBOS_ESPERA`: enviar, mandar, apagar, excluir, publicar, pagar, comprar, responder… (a ação final espera revisão).
- `TRAVAS`: "só rascunho", "sem enviar", "sem apagar", "me mostra antes"… com e sem acento.

## 3. `mente/antecipa.py` — o medidor

Regra:
1. separe a fala em palavras; cada palavra dura 60/150 = 0,4 s;
2. ache a 1ª palavra que é programa e a 1ª que é verbo (seguro ou de risco);
3. a IA pode começar logo depois da última das duas: `inicio = (max(i_app, i_verbo) + 1) × 0,4 s`; sem as duas, ela espera o fim;
4. `ganho = fala_total − inicio`;
5. se houver verbo de risco e nenhuma trava no texto → `espera_revisao = True`.

Inclua 4 pares (jeito comum × jeito que antecipa) em `PARES` e a função `comparar_pares()`.

## 4. `mente/proximo.py` — o previsor

1. `intencao(pedido)` = `"<verbo> <programa>"` usando o medidor (desconhecido = `?`);
2. `Previsor.treinar(lista)`: para cada par seguido (a → b), conte `trans[a][b] += 1`;
3. `sugerir(a, 3)`: os 3 `b` mais contados depois de `a`; completa com os mais comuns no geral;
4. `avaliar(pedidos)`: treina nos 60% primeiros, testa nos seguintes (nunca vistos), conta acerto de primeira, entre os 3 e o chute "sempre o mais comum".

## 5. `mente/escuta.py` — escuta e cuidados

`gasto(plano, minutos_dia, dias)` = horas da semana, % do teto e sobra. `CUIDADOS` com 3 itens em `antes`, `durante` e `depois`.

## 6. `mente/__main__.py` — a linha de comando

`argparse` com 5 subcomandos: `antecipa <pedido…>`, `exemplos`, `proximo [--historico]`, `escuta --plano --minutos-dia [--dias]`, `cuidados`.

## 7. Prompt para a sua IA construir

```text
Crie numa pasta nova o kit le-sua-mente em Python 3, só com a biblioteca padrão, seguindo o PLAYBOOK.md deste repositório (árvore de pastas, regras do medidor, do previsor e da escuta, linha de comando com 5 subcomandos). Escreva os testes em testes/test_kit.py e rode `python3 -m unittest discover -s testes -t .` até passar. Não instale nada com pip. Me mostre a saída de `python3 -m mente exemplos` e de `python3 -m mente proximo`.
```

## 8. Testes

```bash
python3 -m unittest discover -s testes -t .     # Ran 11 tests … OK
python3 -m mente exemplos                       # Tempo ganho somado: jeito comum 0.0 s · jeito que antecipa 19.2 s
python3 -m mente proximo                        # Acertou o próximo pedido de primeira: 16 de 20 (80.0%)
python3 -m mente escuta --plano pro200 --minutos-dia 90   # 7.5 h → 75.0% do teto
```

## 9. Com a sua lista de pedidos

Escreva `meus-pedidos.txt` com um pedido por linha, na ordem em que você pediu (linhas com `#` são ignoradas), e rode `python3 -m mente proximo --historico meus-pedidos.txt`. Pedido que cai em `? ?` pede palavras novas em `mente/dados.py`.

## 10. Agendamento

Não precisa: o kit roda quando você chama. Se quiser a nota do previsor toda semana, um `cron` com `python3 -m mente proximo --historico …` basta.
