# 🧠 AI will read your mind — Reads Your Mind kit

[![AI will read your mind](guia/assets/banner-en.jpg)](https://inematds.github.io/le-sua-mente/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

Skydive, launched by OpenAI on 14/12/2026, is a mode in ChatGPT for Mac that sees your screen live and often starts the task while you're still asking. This free kit helps you phrase requests so the AI can start early without accidentally sending or deleting anything. It has three parts. The timing tool shows the word at which the AI can start. The predictor suggests your next request based on your list. The listening calculator shows how much of your plan allowance you'd use by leaving listening on and includes a safety checklist. The kit runs on Python 3 and works without turning on Skydive or accessing your account.

## 📖 User guide

The full guide covers what changed, the 3 parts, the safeguards, and the prompt you can paste into your AI. **https://inematds.github.io/le-sua-mente/guia/en/**

Build it from scratch with [PLAYBOOK.md](PLAYBOOK.md).

## Prompt to paste into your AI (Claude Code or Codex)

```text
Read README.en.md and the mente folder in the repository at https://github.com/inematds/le-sua-mente. Explain in plain language what the kit does and what it doesn't do. Wait for my approval before you install or change anything. Once I say yes, download the kit to a folder of mine, run the tests, and show me that they passed. Then run the examples and show me the difference between the usual wording and wording that lets the AI start early. Whenever I give you a request I'd make to an AI on my computer, run the timing tool, tell me the word at which it could start, and rewrite the request with the app and action up front. If the action is risky, put the safeguard up front too. If I give you a list of my requests, run the predictor on it. Finally, ask which plan I have and how many minutes a day I'd leave listening on. Calculate how much of my allowance that would use and show me the safety checklist.
```

## Use it without installing and find the download

- **Just want to understand how it works?** The guide covers the numbers, the safeguards, and how to phrase your requests. [User guide](https://inematds.github.io/le-sua-mente/guia/en/) · [Official OpenAI announcement](https://openai.com/index/meet-skydive/) (checked on 15/12/2026).
- **Where can you download it?** Download or clone the repository to get the folder of Python files. **https://github.com/inematds/le-sua-mente**
- **Want the full Skydive kit?** It covers hours by plan, when to use Skydive or code, and ready-to-use prompts. **https://inematds.github.io/skydive/guia/en/**

## How much it costs

The guide and the kit are free, and the kit runs on your computer with no usage fees. If your AI runs the kit for you, it uses the limit of the plan you already have. Skydive is separate: it requires a Mac and a paid OpenAI plan. Check the price on the official site.

- **🧠 AI:** Claude Code or Codex reads the kit, explains it, runs the commands, and rewrites your prompts. This uses your plan's limit.
- **⚙️ Software, no AI:** The meter, the predictor, the listening calculation, and the list of safeguards run on Python 3, with no AI and no internet.

## What’s in the kit

This kit helps you practice prompts the AI can get a head start on while you're still talking, with a safeguard on risky actions and a tally of how much of your usage limit listening uses. Here’s what you get:

**The main parts**

- **[Early-start meter](mente/antecipa.py)**: shows, in a simulation, which word of your prompt lets the AI start and how many seconds you save.
- **[Risky action alert](mente/antecipa.py)**: warns you when the prompt says to send, delete, or pay without a safeguard, like “draft only.”
- **[Four prompts in two styles](mente/antecipa.py)**: compares the standard style with the early-start style and adds up the seconds saved in the simulation.
- **[Next-prompt predictor](mente/proximo.py)**: reads your list of prompts, suggests three to follow the last one, and shows how often it got it right in the test.
- **[Listening usage tally](mente/escuta.py)**: calculates how much of your weekly allowance (your plan's usage limit) you use based on the minutes per day you enter.
- **[Safeguards checklist](mente/escuta.py)**: shows nine things to check before, during, and after using Skydive.

**What's included**

- **[Numbers and word lists](mente/dados.py)**: stores the hours for each plan and the words the meter recognizes in Portuguese, English, and Spanish.
- **[Example prompt list](exemplos/historico.txt)**: includes 50 made-up prompts from a small shop, so you can test the predictor before using your own list.
- **[Playbook (in Portuguese)](PLAYBOOK.md)**: teaches you to build the kit from scratch, step by step, with a ready-made prompt to paste into your AI.
- **[Automated tests](testes/test_kit.py)**: checks, across 14 tests, whether the meter, the predictor, and the listening tally respond as expected.

## The process, from start to finish (8 steps)

🧠 = you, in a session with your AI or on your Mac · ⚙️ = kit script (runs offline without AI) · 🤖 = Claude Code or Codex running commands for you

| # | Step | Command / what happens | Who |
|---|---|---|---|
| 1 | Paste the prompt | Paste the prompt above into Claude Code or Codex and say yes | 🧠 |
| 2 | Download | `git clone https://github.com/inematds/le-sua-mente && cd le-sua-mente` | 🤖 |
| 3 | Run the tests | `python3 -m unittest discover -s testes -t .` → `Ran 14 tests … OK` | ⚙️ |
| 4 | Run the examples | `python3 -m mente exemplos` → 4 requests phrased both ways. The wording that lets the AI start early saves 19.2 s | ⚙️ |
| 5 | Time your request | `python3 -m mente antecipa "Open the sales spreadsheet and make a chart"` → shows the word at which the AI can start and flags any risky action | ⚙️ |
| 6 | Predict your next request | `python3 -m mente proximo --historico meus-pedidos.txt` → 3 suggestions and an accuracy score. Omit `--historico` to use the sample history | ⚙️ |
| 7 | Check listening usage and safeguards | `python3 -m mente escuta --plano pro200 --minutos-dia 90` and `python3 -m mente cuidados` | ⚙️ |
| 8 | Use Skydive | In ChatGPT for Mac, name the app and action first, state any safeguard up front, and watch what happens. Move the mouse to resume. Press Esc twice to stop. Turn off listening when you're done | 🧠 |

When OpenAI changes the hours for a plan or you want to change which words the timing tool recognizes, edit `mente/dados.py` and run step 3 again (🤖).

---

## Technical setup

### Prerequisites

- Python 3 (tested with Python 3.12 on Linux, 15/12/2026). The kit uses only the standard library, so you can skip `pip`.
- Skydive itself requires a Mac with the ChatGPT app and either a Pro plan (outside the European Economic Area (EU, Iceland, Norway, and Liechtenstein), Switzerland, and the United Kingdom) or a Business Premium plan.

### Commands

```bash
python3 -m mente antecipa "<pedido>"                 # word at which the AI can start, time saved, and risk warning
python3 -m mente exemplos                            # 4 requests comparing usual wording with wording that lets the AI start early
python3 -m mente proximo [--historico arquivo.txt]   # predicts the next request and reports its accuracy
python3 -m mente escuta --plano pro200 --minutos-dia 90 [--dias 5]   # % of the weekly allowance
python3 -m mente cuidados                            # 9 safety tips for before, during, and after use
```

Plans accepted by `escuta` are `pro100`, `pro200`, `pro500`, `pro500-fastest`, and `business-premium`.

### Files

| File | What it does |
|---|---|
| `mente/dados.py` | Sets the speaking rate (150 words/min) and hours by plan (OpenAI, 14/12/2026). Lists apps, safe verbs, risky verbs, and safeguards |
| `mente/antecipa.py` | Simulates speech word by word. The 1st step becomes clear once the request names an app and a verb. If the request uses a risky verb without a safeguard, the final action waits for review |
| `mente/proximo.py` | Converts each request into a “verb + app” pair, counts what follows each pair using a 1-step Markov chain, and suggests 3 next requests. It measures accuracy by training on the first 60% and testing on the rest |
| `mente/escuta.py` | Calculates weekly allowance usage and provides a safety checklist |
| `exemplos/historico.txt` | Fictional sample history with 50 requests from a small shop |
| `testes/test_kit.py` | 14 tests |

### What the tests cover

The timing tests cover requests that name the app and action up front (start at 1.2 s), requests that name no app (wait until the end), and risky actions with and without a safeguard. A risky action without a safeguard triggers a warning. The tests also check the “draft only” safeguard, all 4 example pairs (the wording that lets the AI start early always saves time), and how the kit identifies a request's intent.

The remaining tests cover the predictor's accuracy on the sample history (16 out of 20, better than guessing), suggestions for a request the predictor has never seen, the listening calculation (7.5 h = 75% on Pro 200), invalid plans, requests in English and Spanish (app, action, risk, and safeguard), and all 5 commands from the command line.

### Limits

- The timing tool uses a simple word-based model to show how word order affects when the AI could start. The times are estimates from the model.
- The kit understands requests in Portuguese, English, and Spanish using the lists in `mente/dados.py`. Its output is in Portuguese.
- The predictor uses only “verb + app” pairs. Requests with verbs or apps outside the lists become `?`.
- The 16 out of 20 score comes from a fictional request history. Your score will depend on your own list.

## Based on

- OpenAI's “Meet Skydive” announcement (14/12/2026) describes how Skydive can start the 1st step while you're still describing the request. It reports 17× / 26× speedups for seeing and clicking and ~2 min versus 11 min per task on OSWorld 2.1. It also lists the hours for each plan. Skydive pauses before sending or deleting, moving the mouse resumes it, and pressing Esc twice stops it. Both acting and listening count toward the allowance. Skydive does not store images, video, or audio.

## Self-learning

When something goes wrong or gets corrected, add a line at the top of `FALHAS.md` with what broke and the smallest fix.

## Lessons

- (15/12/2026) For the “draft only” safeguard with and without an accent (“só rascunho”/“so rascunho”), ignore accents when comparing and accept both forms in the test.

MIT License · Free at [inema.club](https://inema.club)