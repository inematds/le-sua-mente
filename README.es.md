# 🧠 La IA va a leer tu mente — kit Lee tu mente

[![La IA va a leer tu mente](guia/assets/banner-es.jpg)](https://inematds.github.io/le-sua-mente/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Skydive, lanzado por OpenAI el 14/12/2026, es un modo de ChatGPT para Mac que ve tu pantalla en directo y a menudo empieza la tarea mientras todavía se la estás pidiendo. Este kit gratuito es para quienes quieren formular sus peticiones de modo que la IA pueda adelantarse sin enviar ni borrar nada por error. Incluye un medidor que muestra en qué palabra de tu petición puede empezar la IA, un predictor que sugiere tu próxima petición a partir de tu lista y una calculadora que estima cuánto consume de tu plan mantener la escucha activada e incluye una lista de precauciones. Para usar el kit basta con Python 3. El kit no activa Skydive ni accede a tu cuenta.

## 📖 Guía de uso

Guía completa (qué ha cambiado, los 3 componentes, las medidas de seguridad y la petición para copiar y pegar): **https://inematds.github.io/le-sua-mente/guia/es/**

Construirlo desde cero: [PLAYBOOK.md](PLAYBOOK.md)

## Petición para pegar en tu IA (Claude Code o Codex)

```text
Lee el repositorio https://github.com/inematds/le-sua-mente (el README.es.md y la carpeta mente). Explícame con palabras sencillas qué hace el kit y qué no hace. No instales ni cambies nada hasta que te diga que sí. Cuando te dé permiso, descarga el kit en una carpeta mía, ejecuta las pruebas y muéstrame que han pasado. Después ejecuta los ejemplos y enséñame la diferencia entre la forma habitual de pedir y la que permite a la IA adelantarse. Cada vez que te cuente algo que le pediría a la IA en el ordenador, ejecuta el medidor, dime en qué palabra podría empezar y reescribe la petición poniendo primero el programa y la acción. Si hay alguna acción de riesgo, pon también al principio la instrucción que la limita. Si te doy una lista de mis peticiones, úsala para ejecutar el predictor. Al final, pregúntame qué plan tengo y cuántos minutos al día dejaría activada la escucha, calcula cuánto consumiría de mi cuota y muéstrame la lista de precauciones.
```

## Cómo usarlo sin instalar y dónde descargarlo

- **¿Solo quieres entender cómo funciona, sin instalar nada?** La [guía](https://inematds.github.io/le-sua-mente/guia/es/) recoge las cifras, las medidas de seguridad y cómo formular las peticiones. Fuente oficial: [anuncio de OpenAI](https://openai.com/index/meet-skydive/) (consultado el 15/12/2026).
- **¿Dónde descargarlo?** No hay instalador. El kit es una carpeta con archivos de Python. Repositorio: **https://github.com/inematds/le-sua-mente**
- **¿Quieres el kit completo de Skydive** (horas del plan, Skydive o código, peticiones listas para usar)? **https://inematds.github.io/skydive/guia/es/**

## Cuánto cuesta

La guía y el kit son gratuitos, y el kit funciona en tu computadora sin cobro por uso. Si tu IA ejecuta el kit por ti, consume el límite del plan que ya tienes. Skydive va aparte: requiere una Mac y un plan de pago de OpenAI. Consulta el precio en el sitio oficial.

- **🧠 IA:** Claude Code o Codex lee el kit, lo explica, ejecuta los comandos y reescribe tus instrucciones. Eso consume el límite de tu plan.
- **⚙️ Programa, sin IA:** El medidor, el predictor, el cálculo de la escucha y la lista de precauciones funcionan con Python 3, sin IA y sin internet.

## Qué incluye el kit

Este kit te ayuda a practicar instrucciones que la IA puede adelantar mientras hablas, con protección en las acciones de riesgo y el cálculo de lo que consume la escucha. Para eso, recibes lo siguiente:

**Las piezas principales**

- **[Medidor de anticipación](mente/antecipa.py)**: muestra, en una simulación, en qué palabra de la instrucción ya puede empezar la IA y cuántos segundos ahorras.
- **[Aviso de acción de riesgo](mente/antecipa.py)**: avisa cuando la instrucción pide enviar, borrar o pagar sin una protección, como “solo un borrador”.
- **[Cuatro instrucciones en dos versiones](mente/antecipa.py)**: compara la forma habitual con la forma que se anticipa y suma los segundos ahorrados en la simulación.
- **[Predictor de la próxima instrucción](mente/proximo.py)**: lee tu lista de instrucciones, sugiere tres para después de la última y muestra cuántas veces acertó en la prueba.
- **[Cálculo de la escucha activa](mente/escuta.py)**: calcula cuánto de tu cuota semanal (el límite de uso del plan) consumes con los minutos por día que indiques.
- **[Lista de precauciones](mente/escuta.py)**: muestra nueve precauciones para revisar antes, durante y después de usar Skydive.

**Qué más incluye**

- **[Cifras y listas de palabras](mente/dados.py)**: guarda las horas de cada plan y las palabras que el medidor reconoce en portugués, inglés y español.
- **[Lista de instrucciones de ejemplo](exemplos/historico.txt)**: trae 50 instrucciones inventadas de una tienda pequeña, para que pruebes el predictor antes de usar tu propia lista.
- **[Playbook (en portugués)](PLAYBOOK.md)**: enseña a construir el kit desde cero, paso a paso, con una instrucción lista para pegar en tu IA.
- **[Pruebas automáticas](testes/test_kit.py)**: comprueba, en 14 pruebas, si el medidor, el predictor y el cálculo de la escucha responden como se espera.

## El proceso, de principio a fin (8 pasos)

🧠 = tú, en una sesión con tu IA o en el Mac · ⚙️ = script del kit (sin IA ni internet) · 🤖 = Claude Code o Codex ejecutando el paso por ti

| # | Paso | Comando / qué ocurre | Quién |
|---|---|---|---|
| 1 | Petición | pega la petición anterior en Claude Code o Codex y di que sí | 🧠 |
| 2 | Descargar | `git clone https://github.com/inematds/le-sua-mente && cd le-sua-mente` | 🤖 |
| 3 | Pruebas | `python3 -m unittest discover -s testes -t .` → `Ran 14 tests … OK` | ⚙️ |
| 4 | Ejemplos | `python3 -m mente exemplos` → 4 peticiones formuladas de las dos formas. La que permite a la IA adelantarse ahorra 19,2 s | ⚙️ |
| 5 | Medir tu petición | `python3 -m mente antecipa "Abre la hoja de cálculo de ventas y haz un gráfico"` → indica en qué palabra empieza la IA y muestra el aviso de riesgo | ⚙️ |
| 6 | Próxima petición | `python3 -m mente proximo --historico meus-pedidos.txt` → 3 sugerencias y la puntuación de acierto (sin `--historico`, usa el ejemplo) | ⚙️ |
| 7 | Escucha y precauciones | `python3 -m mente escuta --plano pro200 --minutos-dia 90` y `python3 -m mente cuidados` | ⚙️ |
| 8 | Usar Skydive | en ChatGPT para Mac, indica primero el programa y la acción, pon al principio cualquier instrucción que limite la acción y observa lo que hace. Mover el ratón reanuda la tarea y pulsar Esc dos veces la detiene. Cuando termines, desactiva la escucha | 🧠 |

Cuando OpenAI cambie alguna cifra (las horas por plan) o quieras usar otras palabras en el medidor, edita `mente/dados.py` y vuelve a ejecutar el paso 3 (🤖).

---

## Instalación técnica

### Requisitos previos

- Python 3 (probado con Python 3.12 en Linux, 15/12/2026). Solo usa la biblioteca estándar, así que no hace falta instalar nada con `pip`.
- Para usar Skydive, necesitas un Mac con la aplicación de ChatGPT y un plan Pro (fuera del Espacio Económico Europeo (UE, Islandia, Noruega y Liechtenstein), Suiza y el Reino Unido) o Business Premium.

### Comandos

```bash
python3 -m mente antecipa "<pedido>"                 # en qué palabra puede empezar la IA, tiempo ahorrado y aviso de riesgo
python3 -m mente exemplos                            # 4 peticiones formuladas de dos maneras: la habitual y la que permite a la IA adelantarse
python3 -m mente proximo [--historico arquivo.txt]   # predictor de la próxima petición, con puntuación de acierto
python3 -m mente escuta --plano pro200 --minutos-dia 90 [--dias 5]   # % de la cuota semanal
python3 -m mente cuidados                            # 9 precauciones para antes, durante y después
```

Planes aceptados en `escuta`: `pro100`, `pro200`, `pro500`, `pro500-fastest`, `business-premium`.

### Archivos

| Archivo | Qué hace |
|---|---|
| `mente/dados.py` | velocidad del habla (150 palabras/min), horas por plan (OpenAI, 14/12/2026), listas de programas, verbos seguros, verbos de riesgo e instrucciones que limitan la acción |
| `mente/antecipa.py` | simula el habla palabra por palabra. El 1.º paso queda claro cuando ya se han mencionado un programa y un verbo. Si hay un verbo de riesgo y ninguna instrucción que limite la acción, la acción final queda pendiente de revisión |
| `mente/proximo.py` | convierte cada petición en «verbo programa», cuenta qué viene después (cadena de Markov de 1 paso) y propone 3 sugerencias. Evalúa el predictor entrenándolo con el primer 60% de las peticiones y probándolo con el resto |
| `mente/escuta.py` | cálculo de la cuota semanal y lista de precauciones |
| `exemplos/historico.txt` | lista de EJEMPLO (inventada) con 50 peticiones de una tienda pequeña |
| `testes/test_kit.py` | 14 pruebas |

### Qué cubren las pruebas

Programa y acción al principio (empieza en 1,2 s), petición sin programa (espera hasta el final), acción de riesgo sin una instrucción que la limite (aviso) y con ella («solo un borrador»), los 4 pares de ejemplos (la formulación que permite a la IA adelantarse siempre ahorra tiempo), la intención de una petición, la puntuación del predictor en el ejemplo (16 de 20, por encima del azar), las sugerencias para una petición que el predictor no ha visto antes, el cálculo de la escucha (7,5 h = 75% en Pro 200), un plan no válido, peticiones en inglés y español (programa, acción, riesgo e instrucción que limita la acción) y los 5 comandos desde la línea de comandos.

### Límites

- El medidor es un modelo sencillo basado en palabras. Muestra el efecto del ORDEN de la petición, sin medir el tiempo real de Skydive.
- Entiende peticiones en portugués, inglés y español (las listas están en `mente/dados.py`). El kit responde en portugués.
- El predictor solo tiene en cuenta «verbo + programa». Las peticiones con verbos o programas que no figuran en las listas se convierten en `?`.
- Los 16 de 20 corresponden a una lista inventada. Con tu lista, la puntuación cambia.

## Basado en

- Anuncio «Meet Skydive», OpenAI, 14/12/2026. Skydive empieza el 1.º paso mientras describes la petición. Puede ver y hacer clic 17× / 26× más rápido y tarda ~2 min frente a 11 min por tarea en OSWorld 2.1. Las horas dependen del plan. Hace una pausa antes de enviar o borrar, mover el ratón reanuda la tarea y pulsar Esc dos veces la detiene. Consume la cuota cuando actúa y mientras escucha. No guarda imágenes, vídeo ni audio.

## Aprendizaje continuo

Cuando algo falla o se corrige, la lección se añade en una línea al principio de `FALHAS.md` con lo que falló y la corrección mínima.

## Lecciones

- (15/12/2026) Instrucción con y sin tilde («só rascunho» / «so rascunho»). Comparar sin tilde y aceptar las dos formas en la prueba.

Licencia MIT · Gratis en [inema.club](https://inema.club)