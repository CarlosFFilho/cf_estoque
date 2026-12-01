from zoneinfo import ZoneInfo


TABELA = "estoque_vendas"
FUSO = ZoneInfo("America/Sao_Paulo")
PAGINA = 1000
LOTE_INSERCAO = 500

LOJAS = [f"S{i:03d}" for i in range(1, 6)]
PRODUTOS = [f"P{i:04d}" for i in range(1, 21)]

CLIMAS_UI = ["ensolarado", "nublado", "chuvoso", "quente", "frio"]
CLIMA_EN = {
    "ensolarado": "sunny", "sol": "sunny", "limpo": "clear",
    "nublado": "cloudy", "chuvoso": "rainy", "chuva": "rainy",
    "tempestade": "stormy", "ventoso": "windy", "frio": "cold",
    "quente": "hot", "neve": "snowy", "nevoeiro": "foggy", "neblina": "foggy",
}

# Paleta

COR_FUNDO_PAGINA = "#F5F9FF"
COR_FUNDO_SIDEBAR = "#0B2A5B"
COR_TEXTO_SIDEBAR = "#FFFFFF"
COR_DESTAQUE = "#1E66F5"
COR_DESTAQUE_HOVER = "#0B4FD1"
COR_BARRA = "#E3E7ED"
COR_BOTAO = "#C9CFD8"
COR_BOTAO_HOVER = "#B4BCC8"
COR_TEXTO_BOTAO = "#0B2A5B"
COR_BOTAO_ATIVO = "#0B2A5B"
LARGURA_SIDEBAR = 350
ESCALA_AZUL = ["#BFD4F6", "#7FA6EE", "#1E66F5", "#0B4FD1", "#0B2A5B"]
COR_CARTAO = "#CDE6FF"
COR_BORDA_CARTAO = "#A9D1F7"
COR_TEXTO_GRAFICO = "#0B2A5B"