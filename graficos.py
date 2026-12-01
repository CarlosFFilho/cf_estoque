from datetime import date
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import streamlit as st

from config import (
    ESCALA_AZUL, COR_DESTAQUE, COR_FUNDO_SIDEBAR,
    COR_TEXTO_GRAFICO, COR_CARTAO, COR_BORDA_CARTAO,
)
from historico import formatar_brl


# 7. GRÁFICOS

def _estilo_grafico(fig, altura=300):
    texto = dict(color=COR_TEXTO_GRAFICO)
    fig.update_layout(
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(color=COR_TEXTO_GRAFICO, family="Source Sans Pro, sans-serif"),
        title_font=dict(size=16, color=COR_TEXTO_GRAFICO),
        legend=dict(font=texto),
        hoverlabel=dict(bgcolor="white", font=texto),
        separators=",.",
        margin=dict(l=10, r=10, t=50, b=30),
        height=altura,
    )
    
    fig.update_xaxes(gridcolor="#D9E2F2", title=None, tickfont=texto, automargin=True,
                     title_standoff=15)
    fig.update_yaxes(gridcolor="#D9E2F2", tickfont=texto, title_font=texto, automargin=True,
                     title_standoff=15)

    titulo = fig.layout.title.text
    if titulo and not titulo.startswith("<b>"):
        fig.update_layout(title_text=f"<b>{titulo}</b>")
    fig.update_layout(title=dict(x=0, xanchor="left"))
    return fig


def _mostrar_grafico(fig, altura=300):
    _estilo_grafico(fig, altura)
    st.plotly_chart(fig, use_container_width=True, theme=None)


def grafico_estoque(df: pd.DataFrame, loja: str, fim: date):
    if df.empty:
        st.info("Nenhum registro para a seleção atual.")
        return

    ultimo = (
        df.sort_values("data")
        .drop_duplicates("id_produto", keep="last")
        .sort_values("id_produto")
    )

    fig = px.bar(
        ultimo,
        x="id_produto",
        y="nivel_estoque",
        color="nivel_estoque",
        color_continuous_scale=ESCALA_AZUL,
        text="nivel_estoque",
        hover_data={"data": "|%d/%m/%Y", "nivel_estoque": True, "id_produto": False},
        labels={"id_produto": "Produto", "nivel_estoque": "Nível de estoque", "data": "Data"},
        title=f"Nível de estoque – {loja} (até {fim:%d/%m/%Y})",
    )
    fig.update_traces(textposition="outside", marker_line_width=0, cliponaxis=False)
    fig.update_layout(coloraxis_showscale=False, xaxis=dict(type="category"))
    fig.update_yaxes(title="Nível de estoque", range=[0, ultimo["nivel_estoque"].max() * 1.15])

    _mostrar_grafico(fig, altura=230)


def _cartao_kpi(coluna, rotulo: str, valor: str):
    valor = valor.replace("$", "&#36;")
    coluna.markdown(
        f'<div style="background:{COR_CARTAO}; border:1px solid {COR_BORDA_CARTAO}; '
        'border-radius:12px; padding:18px 12px; text-align:center; '
        'box-shadow:0 1px 3px rgba(11,42,91,0.12); margin-bottom:14px;">'
        f'<div style="font-size:0.8rem; font-weight:700; letter-spacing:0.05em; '
        f'color:{COR_TEXTO_GRAFICO};">{rotulo}</div>'
        f'<div style="font-size:1.9rem; font-weight:800; line-height:1.3; '
        f'color:{COR_TEXTO_GRAFICO};">{valor}</div>'
        '</div>',
        unsafe_allow_html=True,
    )


def grafico_kpis_vendas(df: pd.DataFrame):
    if df.empty:
        st.info("Não há vendas registradas para os filtros selecionados.")
        return

    col1, col2 = st.columns(2)
    _cartao_kpi(col1, "FATURAMENTO TOTAL", formatar_brl(df["faturamento"].sum()))
    _cartao_kpi(col2, "UNIDADES VENDIDAS", f"{df['unidades_vendidas'].sum():,.0f}".replace(",", "."))


def grafico_faturamento_tempo(df: pd.DataFrame):
    if df.empty:
        st.info("Sem dados para construir o gráfico de faturamento.")
        return

    diario = (
        df.groupby("data", as_index=False)
        .agg(faturamento=("faturamento", "sum"))
        .sort_values("data")
    )
    diario["acumulado"] = diario["faturamento"].cumsum()

    fig = make_subplots(specs=[[{"secondary_y": True}]])

    fig.add_trace(
        go.Scatter(
            x=diario["data"], y=diario["acumulado"],
            name="Acumulado no período",
            mode="lines", fill="tozeroy",
            line=dict(color=COR_DESTAQUE, width=1.5),
            fillcolor="rgba(30, 102, 245, 0.18)",
            hovertemplate="Acumulado: R$ %{y:,.2f}<extra></extra>",
        ),
        secondary_y=False,
    )
    fig.add_trace(
        go.Scatter(
            x=diario["data"], y=diario["faturamento"],
            name="Faturamento diário",
            mode="lines+markers",
            line=dict(color=COR_FUNDO_SIDEBAR, width=1.5),
            marker=dict(size=4),
            hovertemplate="Diário: R$ %{y:,.2f}<extra></extra>",
        ),
        secondary_y=True,
    )

    fig.update_layout(
        title="Faturamento diário e acumulado",
        hovermode="x unified",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
    )
    fig.update_xaxes(hoverformat="%d/%m/%Y")

    fig.update_yaxes(title_text="Acumulado (R$)", tickformat=".3s", rangemode="tozero",
                     side="right", showgrid=False, secondary_y=False)
    fig.update_yaxes(title_text="Diário (R$)", tickformat=".3s", rangemode="tozero",
                     side="left", showgrid=True, secondary_y=True)

    _mostrar_grafico(fig, altura=340)


def grafico_ranking_vendas(df: pd.DataFrame):
    if df.empty:
        st.info("Sem dados para construir o ranking.")
        return

    col1, col2 = st.columns(2)
    dimensao = col1.selectbox("Agrupar ranking por", ["Produto", "Categoria"],
                              key="ranking_dimensao")
    metrica = col2.selectbox("Classificar por", ["Faturamento", "Unidades vendidas"],
                             key="ranking_metrica")

    coluna = "id_produto" if dimensao == "Produto" else "categoria"
    valor = "faturamento" if metrica == "Faturamento" else "unidades_vendidas"

    ranking = (
        df.groupby(coluna, as_index=False)
        .agg(resultado=(valor, "sum"))
        .sort_values("resultado", ascending=False)
        .head(10)
        .sort_values("resultado", ascending=True)
    )

    fig = px.bar(
        ranking,
        x="resultado",
        y=coluna,
        orientation="h",
        text="resultado",
        color="resultado",
        color_continuous_scale=ESCALA_AZUL,
        labels={coluna: dimensao,
                "resultado": "Faturamento (R$)" if valor == "faturamento" else "Unidades vendidas"},
        title=f"Top 10 {dimensao.lower()}s por {metrica.lower()}",
    )
    if valor == "faturamento":
        texto = "R$ %{x:.3s}"
        hover = f"{dimensao}: %{{y}}<br>Faturamento: R$ %{{x:,.2f}}<extra></extra>"
    else:
        texto = "%{x:,.0f}"
        hover = f"{dimensao}: %{{y}}<br>Unidades: %{{x:,.0f}}<extra></extra>"

    fig.update_traces(textposition="outside", marker_line_width=0, cliponaxis=False, texttemplate=texto, hovertemplate=hover)
    fig.update_layout(coloraxis_showscale=False, yaxis=dict(type="category", title=None))
    fig.update_xaxes(range=[0, ranking["resultado"].max() * 1.2])
    if valor == "faturamento":
        fig.update_xaxes(tickformat=".3s")

    _mostrar_grafico(fig, altura=350)


def grafico_calor_vendas(df: pd.DataFrame):
    if df.empty:
        st.info("Sem dados para construir o mapa de calor.")
        return

    metricas = {"Faturamento": "faturamento", "Unidades vendidas": "unidades_vendidas"}
    metrica = st.selectbox("Métrica do mapa de calor", list(metricas), key="heatmap_metrica")

    calor = (
        df.assign(dia_semana=df["data"].dt.dayofweek, mes=df["data"].dt.month)
        .pivot_table(index="dia_semana", columns="mes", values=metricas[metrica],
                     aggfunc="sum", fill_value=0)
        .reindex(index=range(7), columns=range(1, 13), fill_value=0)
    )
    calor.index = ["Segunda", "Terça", "Quarta", "Quinta", "Sexta", "Sábado", "Domingo"]
    calor.columns = ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun",
                     "Jul", "Ago", "Set", "Out", "Nov", "Dez"]

    fig = px.imshow(
        calor,
        color_continuous_scale=ESCALA_AZUL,
        aspect="auto",
        labels={"x": "Mês", "y": "Dia da semana", "color": metrica},
        title=f"Mapa de calor — {metrica.lower()} por dia e mês",
    )
    fig.update_layout(coloraxis_colorbar_title=metrica, yaxis=dict(autorange="reversed"))

    _mostrar_grafico(fig, altura=320)


ESTACOES_PT = {"Summer": "Verão", "Autumn": "Outono", "Winter": "Inverno", "Spring": "Primavera"}
ORDEM_ESTACOES = list(ESTACOES_PT.values())


def grafico_sazonalidade(df: pd.DataFrame):
    if df.empty:
        st.info("Sem dados para construir o gráfico de sazonalidade.")
        return

    col1, col2 = st.columns(2)
    metrica = col1.selectbox("Métrica da sazonalidade", ["Faturamento", "Unidades vendidas"],
                             key="sazon_metrica")
    modo = col2.selectbox("Agregação", ["Total no período", "Média diária"],
                          key="sazon_modo")

    valor = "faturamento" if metrica == "Faturamento" else "unidades_vendidas"

    d = df.assign(estacao=df["sazonalidade"].map(ESTACOES_PT)).dropna(subset=["estacao"])
    if d.empty:
        st.info("Sem registros com sazonalidade informada para a seleção.")
        return

    diario = d.groupby(["estacao", "data"], as_index=False)[valor].sum()

    if modo == "Total no período":
        agg = diario.groupby("estacao")[valor].sum()
    else:
        agg = diario.groupby("estacao")[valor].mean()

    dias = diario.groupby("estacao")["data"].nunique()

    resultado = (
        pd.DataFrame({"resultado": agg, "dias": dias})
        .reindex(ORDEM_ESTACOES)
        .dropna()
        .reset_index(names="estacao")
    )

    rotulo = "Faturamento (R$)" if valor == "faturamento" else "Unidades vendidas"

    fig = px.bar(
        resultado,
        x="estacao",
        y="resultado",
        color="resultado",
        color_continuous_scale=ESCALA_AZUL,
        text="resultado",
        custom_data=["dias"],
        labels={"estacao": "Estação", "resultado": rotulo},
        title=f"{metrica} por estação ({modo.lower()})",
    )

    if valor == "faturamento":
        texto = "R$ %{y:.3s}"
        hover = ("Estação: %{x}<br>Faturamento: R$ %{y:,.2f}"
                 "<br>Dias com registro: %{customdata[0]}<extra></extra>")
    else:
        texto = "%{y:,.0f}"
        hover = ("Estação: %{x}<br>Unidades: %{y:,.0f}"
                 "<br>Dias com registro: %{customdata[0]}<extra></extra>")

    fig.update_traces(textposition="outside", marker_line_width=0, cliponaxis=False,
                      texttemplate=texto, hovertemplate=hover)
    fig.update_layout(coloraxis_showscale=False)
    fig.update_xaxes(type="category", categoryorder="array", categoryarray=ORDEM_ESTACOES)
    fig.update_yaxes(title=rotulo, range=[0, resultado["resultado"].max() * 1.2])
    if valor == "faturamento":
        fig.update_yaxes(tickformat=".3s")

    _mostrar_grafico(fig, altura=320)

@st.fragment
def secao_ranking(df: pd.DataFrame):
    st.subheader("Ranking de vendas por produto e categoria")
    grafico_ranking_vendas(df)


@st.fragment
def secao_calor(df: pd.DataFrame):
    st.subheader("Padrões de vendas e faturamento")
    grafico_calor_vendas(df)


@st.fragment
def secao_sazonalidade(df: pd.DataFrame):
    st.subheader("Vendas e faturamento por sazonalidade")
    grafico_sazonalidade(df)
