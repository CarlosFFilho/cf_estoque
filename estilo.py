from string import Template
import streamlit as st

from config import (
    COR_FUNDO_PAGINA, COR_FUNDO_SIDEBAR, COR_TEXTO_SIDEBAR,
    COR_DESTAQUE, COR_DESTAQUE_HOVER, COR_BARRA, COR_BOTAO,
    COR_BOTAO_HOVER, COR_TEXTO_BOTAO, COR_BOTAO_ATIVO, LARGURA_SIDEBAR,
)


# 8. ESTILO

CSS = Template("""
<style>

/* Página e barra lateral */

[data-testid="stApp"] { background-color: ${cor_pagina}; }
[data-testid="stSidebar"] { background-color: ${cor_sidebar}; }
[data-testid="stSidebar"][aria-expanded="true"] {
    min-width: ${largura_sidebar}px;
    max-width: ${largura_sidebar}px;
}
[data-testid="stSidebarHeader"] { display: none !important; }
[data-testid="stSidebarUserContent"],
[data-testid="stSidebar"] .block-container {
    padding-top: 0.5rem !important;
    padding-bottom: 0.5rem !important;
}
[data-testid="stSidebar"] [data-testid="stVerticalBlock"] { gap: 0.4rem !important; }
[data-testid="stSidebar"] hr { margin: 0.3rem 0 !important; }

[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] h4,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] p { color: ${cor_texto_sidebar}; }
[data-testid="stSidebar"] h3 {
    border-bottom: 2px solid ${cor_destaque};
    padding-bottom: 4px;
    padding-top: 0 !important;
    margin-top: 0 !important;
    margin-bottom: 0 !important;
}


/* Formulários */

[data-testid="stSidebar"] [data-testid="stForm"] { padding: 0.6rem !important; }
[data-testid="stSidebar"] [data-testid="stForm"] [data-testid="stVerticalBlock"] { gap: 0.3rem !important; }
[data-testid="stSidebar"] [data-testid="stWidgetLabel"] {
    min-height: 0 !important;
    margin-bottom: 0.1rem !important;
}
[data-testid="stSidebar"] [data-testid="stWidgetLabel"] p {
    font-size: 0.75rem !important;
    line-height: 1.1 !important;
}


/* Botões de enviar */

[data-testid="stFormSubmitButton"] button {
    background-color: ${cor_destaque};
    color: white;
    border: none;
}
[data-testid="stFormSubmitButton"] button:hover {
    background-color: ${cor_destaque_hover};
    color: white;
}
[data-testid="stSidebar"] [data-testid="stFormSubmitButton"] button {
    min-height: 1.9rem !important;
    height: 1.9rem !important;
    padding: 0 0.5rem !important;
}


/* Campos */

[data-testid="stSidebar"] [data-testid="stNumberInputContainer"],
[data-testid="stSidebar"] [data-testid="stNumberInput"] input {
    min-height: 1.8rem !important;
    height: 1.8rem !important;
    max-height: 1.8rem !important;
    box-sizing: border-box !important;
}
[data-testid="stSidebar"] [data-testid="stNumberInput"] button {
    height: 1.8rem !important;
    min-height: 1.8rem !important;
}
[data-testid="stSidebar"] [data-testid="stSelectbox"] [data-baseweb="select"],
[data-testid="stSidebar"] [data-testid="stSelectbox"] [data-baseweb="select"] > div {
    min-height: 1.8rem !important;
    height: 1.8rem !important;
    max-height: 1.8rem !important;
    padding-top: 0 !important;
    padding-bottom: 0 !important;
    align-items: center !important;
    box-sizing: border-box !important;
}
[data-testid="stSidebar"] [data-testid="stSelectbox"] [data-baseweb="select"] > div > div {
    padding-top: 0 !important;
    padding-bottom: 0 !important;
    margin: 0 !important;
    line-height: 1.8rem !important;
    font-size: 0.85rem !important;
}
[data-testid="stSidebar"] [data-testid="stSelectbox"] svg {
    height: 1rem !important;
    width: 1rem !important;
}


/* Área principal */

[data-testid="stHeader"] { display: none !important; }
[data-testid="stAppViewContainer"] > .main,
[data-testid="stMain"],
[data-testid="stMainBlockContainer"],
.block-container {
    padding: 0 !important;
    max-width: 100% !important;
}
[data-testid="stMainBlockContainer"] > [data-testid="stVerticalBlock"] { gap: 0 !important; }


/* Barra superior */

.st-key-barra_topo {
    background-color: ${cor_barra};
    border-bottom: 3px solid ${cor_sidebar};
    border-radius: 0;
    padding: 12px 24px;
    margin: 0 !important;
    width: 100%;
}
.st-key-barra_topo p {
    color: ${cor_texto_botao};
    font-weight: 700;
}
.st-key-barra_topo [data-testid="stElementContainer"] {
    width: 100% !important;
    max-width: 100% !important;
    margin-left: 0 !important;
    padding-left: 0 !important;
}
.st-key-barra_topo [data-testid="stWidgetLabel"],
.st-key-barra_topo [data-testid="stWidgetLabel"] p,
.st-key-barra_topo label,
.st-key-barra_topo label p {
    white-space: nowrap !important;
    width: auto !important;
    min-width: max-content !important;
    flex: none !important;
    word-break: keep-all !important;
}


/* Botões dos filtros */

.st-key-barra_topo [data-testid="stButtonGroup"] button {
    background-color: ${cor_botao} !important;
    color: ${cor_texto_botao} !important;
    border: 1px solid ${cor_botao_hover} !important;
    border-radius: 6px !important;
    width: 100% !important;
    min-width: 0 !important;
    margin: 0 !important;
    flex: none !important;
    height: 1.1rem !important;
    min-height: 1.1rem !important;
    padding: 0 !important;
}
.st-key-barra_topo [data-testid="stButtonGroup"] button:hover {
    background-color: ${cor_botao_hover} !important;
}
.st-key-barra_topo [data-testid="stButtonGroup"] button p {
    font-size: 0.8rem !important;
    line-height: 1 !important;
    white-space: nowrap;
}
.st-key-barra_topo [data-testid="stButtonGroup"] button[kind$$="Active"],
.st-key-barra_topo [data-testid="stButtonGroup"] button[aria-checked="true"],
.st-key-barra_topo [data-testid="stButtonGroup"] button[aria-pressed="true"] {
    background-color: ${cor_botao_ativo} !important;
    color: #FFFFFF !important;
    border: 1px solid ${cor_botao_ativo} !important;
}
.st-key-barra_topo [data-testid="stButtonGroup"] button[kind$$="Active"] p,
.st-key-barra_topo [data-testid="stButtonGroup"] button[aria-checked="true"] p,
.st-key-barra_topo [data-testid="stButtonGroup"] button[aria-pressed="true"] p {
    color: #FFFFFF !important;
}


/* Loja e Produtos: mesma grade de 20 colunas, recuada à direita do rótulo */

.st-key-filtro_loja,
.st-key-filtro_produtos {
    position: relative !important;
    width: 100% !important;
    margin: 0 !important;
    padding: 0 !important;
}
.st-key-filtro_loja [data-testid="stButtonGroup"],
.st-key-filtro_produtos [data-testid="stButtonGroup"] {
    display: grid !important;
    grid-template-columns: repeat(20, minmax(0, 1fr)) !important;
    gap: 4px !important;
    margin: 0 0 0 100px !important;
    padding: 0 !important;
    width: calc(100% - 154px) !important;
    max-width: calc(100% - 154px) !important;
}
.st-key-filtro_loja [data-testid="stButtonGroup"] > div,
.st-key-filtro_produtos [data-testid="stButtonGroup"] > div {
    display: contents !important;
}
.st-key-filtro_loja [data-testid="stWidgetLabel"],
.st-key-filtro_produtos [data-testid="stWidgetLabel"] {
    position: absolute !important;
    left: 0 !important;
    top: 0 !important;
    margin: 0 !important;
}


/* Conteúdo abaixo da barra */

.st-key-conteudo { padding: 1rem 2rem; }
.st-key-conteudo h1, .st-key-conteudo h2, .st-key-conteudo h3,
.st-key-conteudo [data-testid="stWidgetLabel"] p,
.st-key-conteudo [data-testid="stCaptionContainer"] { color: ${cor_texto_botao}; }

/* Botão de sugestões*/

.st-key-btn_sugestoes button {
    background-color: ${cor_destaque};
    border: none;
    border-radius: 6px;
}
.st-key-btn_sugestoes button:hover { background-color: ${cor_destaque_hover}; }
.st-key-btn_sugestoes button p { color: #FFFFFF !important; font-weight: 700; }
</style>
""")


def aplicar_estilo():
    st.markdown(
        CSS.substitute(
            cor_pagina=COR_FUNDO_PAGINA,
            cor_sidebar=COR_FUNDO_SIDEBAR,
            cor_texto_sidebar=COR_TEXTO_SIDEBAR,
            cor_destaque=COR_DESTAQUE,
            cor_destaque_hover=COR_DESTAQUE_HOVER,
            cor_barra=COR_BARRA,
            cor_botao=COR_BOTAO,
            cor_botao_hover=COR_BOTAO_HOVER,
            cor_texto_botao=COR_TEXTO_BOTAO,
            cor_botao_ativo=COR_BOTAO_ATIVO,
            largura_sidebar=LARGURA_SIDEBAR,
        ),
        unsafe_allow_html=True,
    )

