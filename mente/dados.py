"""Dados do kit. Só entra o que a fonte diz.

Fonte: anúncio da OpenAI "Meet Skydive" (openai.com/index/meet-skydive), 14/12/2026.
- "will often start working on the first step of a task while you're still describing the full request"
- pausa e pede revisão antes de "sending a message or permanently deleting files"
- consome a franquia "when taking an action or while it's listening"
- horas por semana se toda a franquia for para o Skydive (tabela abaixo)
Quando a OpenAI mudar um número, edite aqui e rode os testes.
"""

# Ritmo de fala usado na simulação (fala calma em português): 150 palavras por minuto.
PALAVRAS_POR_MINUTO = 150

# Horas por semana se a franquia inteira for para o Skydive (OpenAI, 14/12/2026).
HORAS_SEMANA = {
    "pro100": 5.0,
    "pro200": 10.0,
    "pro500": 25.0,
    "pro500-fastest": 2.7,
    "business-premium": 5.0,
}

# Programas que a fala costuma nomear (forma minúscula, sem acento quando dá).
APPS = {
    "planilha", "sheets", "excel", "numbers", "navegador", "chrome", "safari", "google",
    "email", "e-mail", "gmail", "outlook", "notas", "bloco", "notepad", "finder", "pasta",
    "calendario", "calendário", "agenda", "youtube", "spotify", "slack", "whatsapp",
    "telegram", "photoshop", "figma", "notion", "word", "docs", "documento", "terminal",
    "editor", "imovie", "davinci", "canva", "trends", "maps", "mapa", "site", "arquivo",
    # inglês e espanhol: o kit também entende pedidos nessas línguas (as respostas saem em português)
    "spreadsheet", "sheet", "browser", "inbox", "mail", "calendar", "folder", "notes", "file",
    "files", "map", "website", "document", "doc",
    "planilla", "hoja", "navegador", "correo", "calendario", "carpeta", "archivo", "archivos",
}

# Verbos que a IA pode adiantar sem risco: abrem, procuram, leem, preparam.
VERBOS_SEGUROS = {
    "abre", "abra", "abrir", "procura", "procure", "procurar", "pesquisa", "pesquise",
    "pesquisar", "busca", "busque", "buscar", "mostra", "mostre", "mostrar", "le", "lê",
    "leia", "ler", "lista", "liste", "listar", "cria", "crie", "criar", "escreve",
    "escreva", "escrever", "monta", "monte", "montar", "organiza", "organize",
    "organizar", "compara", "compare", "comparar", "desenha", "desenhe", "desenhar",
    "copia", "copie", "copiar", "prepara", "prepare", "preparar", "rascunha", "rascunhe",
    "joga", "jogue", "jogar", "edita", "edite", "editar", "corta", "corte", "cortar",
    "faz", "faça", "fazer",
    # inglês
    "open", "search", "find", "look", "show", "read", "list", "create", "write", "draft",
    "make", "build", "organize", "compare", "draw", "copy", "prepare", "edit", "cut", "play",
    # espanhol
    "abrir", "buscar", "muestra", "mostrar", "lee", "leer", "listar", "crea", "crear",
    "escribe", "escribir", "haz", "hacer", "dibuja", "dibujar", "juega", "jugar",
}

# Verbos cuja ação final espera você terminar e revisar (enviar, apagar, publicar, pagar).
VERBOS_ESPERA = {
    "envia", "envie", "enviar", "manda", "mande", "mandar", "apaga", "apague", "apagar",
    "exclui", "exclua", "excluir", "deleta", "delete", "deletar", "publica", "publique",
    "publicar", "posta", "poste", "postar", "paga", "pague", "pagar", "compra", "compre",
    "comprar", "transfere", "transfira", "transferir", "assina", "assine", "assinar",
    "responde", "responda", "responder", "aceita", "aceite", "aceitar", "cancela",
    "cancele", "cancelar",
    # inglês
    "send", "delete", "remove", "publish", "post", "pay", "buy", "transfer", "sign", "reply",
    "accept", "cancel", "submit",
    # espanhol
    "envía", "envia", "borra", "borrar", "elimina", "eliminar", "transfiere", "firma",
    "firmar", "acepta", "aceptar", "envíalo", "envialo", "envíala", "mándalo", "mandalo",
    "bórralo", "borralo", "publícalo", "publicalo", "págalo",
}

# Frases que travam o risco quando ditas cedo ("sem enviar", "só rascunho").
TRAVAS = ("sem enviar", "nao envie", "não envie", "so rascunho", "só rascunho",
          "sem apagar", "nao apague", "não apague", "sem publicar", "nao publique",
          "não publique", "me mostra antes", "me mostre antes",
          # inglês
          "draft only", "just a draft", "only a draft", "don't send", "do not send", "without sending",
          "don't delete", "do not delete", "without deleting", "don't publish", "show me first",
          # espanhol
          "solo borrador", "sólo borrador", "solo un borrador", "sólo un borrador",
          "solo como borrador", "nada más un borrador", "nada mas un borrador", "sin enviar", "no envíes", "no envies", "sin borrar",
          "no borres", "sin publicar", "muéstrame antes", "muestrame antes")
