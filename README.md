# 🧠 A IA vai ler sua mente — kit Lê sua mente

[![A IA vai ler sua mente](guia/assets/banner.jpg)](https://inematds.github.io/le-sua-mente/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

O Skydive, lançado pela OpenAI em 14/12/2026, é um modo do ChatGPT para Mac que vê a sua tela ao vivo e muitas vezes começa a tarefa enquanto você ainda está pedindo. Este kit gratuito é para quem quer pedir do jeito que a IA adianta, sem que ela envie ou apague algo por engano. Ele traz três peças: o medidor que mostra em que palavra da sua fala a IA já pode começar, o previsor que sugere o seu próximo pedido a partir da sua lista e a conta de quanto a escuta ligada gasta do plano, com a lista de cuidados. Para usar o kit, basta Python 3; ele não liga o Skydive nem entra na sua conta.

## 📖 Guia de uso

Guia completo (o que mudou, as 3 peças, os freios e o pedido para colar): **https://inematds.github.io/le-sua-mente/guia/**

Construir do zero: [PLAYBOOK.md](PLAYBOOK.md)

## Pedido para colar na sua IA (Claude Code ou Codex)

```text
Leia o repositório https://github.com/inematds/le-sua-mente (o README e a pasta mente). Me explique em linguagem simples o que o kit faz e o que ele não faz. Não instale nem mude nada antes do meu sim. Com o meu sim: baixe o kit numa pasta minha, rode os testes e me mostre que passaram. Depois rode os exemplos e me mostre a diferença entre o jeito comum e o jeito que antecipa. Cada vez que eu contar um pedido que eu faria à IA no computador, rode o medidor, diga em que palavra ela já poderia começar e reescreva o pedido com o programa e a ação primeiro e a trava no começo, se houver ação de risco. Se eu te der uma lista dos meus pedidos, rode o previsor nela. No fim, pergunte o meu plano e quantos minutos por dia eu deixaria a escuta ligada, faça a conta da franquia e me mostre a lista de cuidados.
```

## Usar sem instalar e onde baixar

- **Quer só entender, sem instalar?** O [guia](https://inematds.github.io/le-sua-mente/guia/) traz os números, os freios e o jeito de pedir. Fonte oficial: [anúncio da OpenAI](https://openai.com/index/meet-skydive/) (conferido em 15/12/2026).
- **Onde baixar?** Não há instalador: o kit é uma pasta de arquivos Python. Repositório: **https://github.com/inematds/le-sua-mente**
- **Quer o kit Skydive completo** (horas do plano, Skydive ou código, pedidos prontos)? **https://inematds.github.io/skydive/guia/**

## Quanto custa

O guia e o kit são gratuitos e o kit roda no seu computador sem cobrança por uso. Se a sua IA rodar o kit por você, gasta o limite do plano que você já tem. O Skydive é à parte: pede Mac e plano pago da OpenAI. Confira o preço no site oficial.

- **🧠 IA:** O Claude Code ou o Codex lê o kit, explica, roda os comandos e reescreve seus pedidos. Isso gasta o limite do seu plano.
- **⚙️ Programa, sem IA:** O medidor, o previsor, a conta da escuta e a lista de cuidados rodam em Python 3, sem IA e sem internet.

## O que vem no kit

Este kit serve para você treinar pedidos que a IA consegue adiantar enquanto você fala, com trava nas ações de risco e a conta do gasto da escuta. Para isso, você recebe:

**As peças principais**

- **[Medidor de antecipação](mente/antecipa.py)**: mostra, numa simulação, em que palavra do pedido a IA já pode começar e quantos segundos você ganha.
- **[Alerta de ação de risco](mente/antecipa.py)**: avisa quando o pedido manda enviar, apagar ou pagar sem uma trava, como “só rascunho”.
- **[Quatro pedidos em dois jeitos](mente/antecipa.py)**: compara o jeito comum com o jeito que antecipa e soma os segundos ganhos na simulação.
- **[Previsor do próximo pedido](mente/proximo.py)**: lê a lista dos seus pedidos, sugere três para depois do último e mostra quantas vezes acertou no teste.
- **[Conta da escuta ligada](mente/escuta.py)**: calcula quanto da franquia semanal (o limite de uso do plano) você gasta com os minutos por dia que informar.
- **[Lista de cuidados](mente/escuta.py)**: mostra nove cuidados para conferir antes, durante e depois de usar o Skydive.

**O que vem junto**

- **[Números e listas de palavras](mente/dados.py)**: guarda as horas de cada plano e as palavras que o medidor reconhece em português, inglês e espanhol.
- **[Lista de pedidos de exemplo](exemplos/historico.txt)**: traz 50 pedidos inventados de uma loja pequena, para você testar o previsor antes de usar a sua lista.
- **[Playbook](PLAYBOOK.md)**: ensina a construir o kit do zero, passo a passo, com um pedido pronto para colar na sua IA.
- **[Testes automáticos](testes/test_kit.py)**: confere, em 14 testes, se o medidor, o previsor e a conta da escuta respondem como esperado.

## O processo, do início ao fim (8 passos)

🧠 = você, numa sessão com a sua IA ou no Mac · ⚙️ = script do kit (sem IA, sem internet) · 🤖 = Claude Code/Codex rodando por você

| # | Passo | Comando / o que acontece | Quem |
|---|---|---|---|
| 1 | Pedido | cola o pedido acima no Claude Code ou no Codex e diz sim | 🧠 |
| 2 | Baixar | `git clone https://github.com/inematds/le-sua-mente && cd le-sua-mente` | 🤖 |
| 3 | Testes | `python3 -m unittest discover -s testes -t .` → `Ran 14 tests … OK` | ⚙️ |
| 4 | Exemplos | `python3 -m mente exemplos` → 4 pedidos nos dois jeitos; o jeito que antecipa ganha 19,2 s | ⚙️ |
| 5 | Medir o seu pedido | `python3 -m mente antecipa "Abre a planilha de vendas e faz um gráfico"` → em que palavra a IA começa e o alerta de risco | ⚙️ |
| 6 | Próximo pedido | `python3 -m mente proximo --historico meus-pedidos.txt` → 3 sugestões e a nota de acerto (sem `--historico`, usa o exemplo) | ⚙️ |
| 7 | Escuta e cuidados | `python3 -m mente escuta --plano pro200 --minutos-dia 90` e `python3 -m mente cuidados` | ⚙️ |
| 8 | Usar o Skydive | no ChatGPT para Mac: programa e ação primeiro, trava no começo, olhar; mexer o mouse retoma, Esc duas vezes para; ao terminar, parar a escuta | 🧠 |

Quando a OpenAI mudar algum número (horas por plano) ou você quiser outras palavras no medidor, edite `mente/dados.py` e rode o passo 3 de novo (🤖).

---

## Instalação técnica

### Pré-requisitos

- Python 3 (testado com Python 3.12 em Linux, 15/12/2026). Só biblioteca padrão: nada para instalar com `pip`.
- Para usar o Skydive em si: Mac com o app do ChatGPT e plano Pro (fora do Espaço Econômico Europeu (UE, Islândia, Noruega e Liechtenstein), Suíça e Reino Unido) ou Business Premium.

### Comandos

```bash
python3 -m mente antecipa "<pedido>"                 # em que palavra a IA já pode começar, tempo ganho, alerta de risco
python3 -m mente exemplos                            # 4 pedidos: jeito comum × jeito que antecipa
python3 -m mente proximo [--historico arquivo.txt]   # previsor do próximo pedido, com nota medida
python3 -m mente escuta --plano pro200 --minutos-dia 90 [--dias 5]   # % da franquia semanal
python3 -m mente cuidados                            # 9 cuidados: antes, durante, depois
```

Planos aceitos em `escuta`: `pro100`, `pro200`, `pro500`, `pro500-fastest`, `business-premium`.

### Arquivos

| Arquivo | O que faz |
|---|---|
| `mente/dados.py` | ritmo de fala (150 palavras/min), horas por plano (OpenAI, 14/12/2026), listas de programas, verbos seguros, verbos de risco e travas |
| `mente/antecipa.py` | simula a fala palavra por palavra; o 1º passo fica claro quando já houve um programa e um verbo; verbo de risco sem trava = ação final espera revisão |
| `mente/proximo.py` | transforma cada pedido em "verbo programa", conta o que vem depois (cadeia de Markov de 1 passo), sugere 3; avalia treinando nos 60% primeiros e testando no resto |
| `mente/escuta.py` | conta da franquia semanal e a lista de cuidados |
| `exemplos/historico.txt` | lista de EXEMPLO (inventada) com 50 pedidos de uma loja pequena |
| `testes/test_kit.py` | 14 testes |

### O que os testes cobrem

Programa e ação no começo (começa em 1,2 s); pedido sem programa (espera o fim); ação de risco sem trava (alerta) e com trava ("só rascunho"); os 4 pares de exemplo (o jeito que antecipa sempre ganha); a intenção de um pedido; a nota do previsor no exemplo (16 de 20, acima do chute); as sugestões para um pedido nunca visto; a conta da escuta (7,5 h = 75% no Pro 200); plano inválido; pedidos em inglês e espanhol (programa, ação, risco e trava); e os 5 comandos pela linha de comando.

### Limites

- O medidor é um modelo simples de palavras: mostra o efeito da ORDEM do pedido, não o tempo real do Skydive.
- Entende pedidos em português, inglês e espanhol (listas em `mente/dados.py`); as respostas do kit saem em português.
- O previsor só vê "verbo + programa"; pedidos com verbos ou programas fora das listas viram `?`.
- Os 16 de 20 são de uma lista inventada; com a sua lista, a nota muda.

## Baseado em

- Anúncio "Meet Skydive", OpenAI, 14/12/2026: começa o 1º passo enquanto você descreve o pedido; 17× / 26× mais rápido para ver e clicar; ~2 min contra 11 min por tarefa no OSWorld 2.1; horas por plano; pausa antes de enviar ou apagar; mexer o mouse retoma; Esc duas vezes para; gasta a franquia ao agir e enquanto escuta; não guarda imagem, vídeo nem áudio.

## Self-learning

Quando algo der errado ou for corrigido, a lição vira uma linha no topo de `FALHAS.md` (o que quebrou, a menor correção).

## Lessons

- (15/12/2026) Trava com e sem acento ("só rascunho"/"so rascunho"): comparar sem acento e aceitar as duas formas no teste.

Licença MIT · Grátis no [inema.club](https://inema.club)
