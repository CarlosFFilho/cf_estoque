from datetime import date
import pandas as pd
import streamlit as st

from config import TABELA
from banco import supabase, paginar, hoje


# 6. HISTÓRICO:

COLUNAS_HIST = ("data, id_produto, categoria, nivel_estoque, "
                "unidades_vendidas, preco, desconto, sazonalidade")


def _tratar_historico(linhas: list[dict]) -> pd.DataFrame:
    df = pd.DataFrame(linhas)
    if df.empty:
        return df
    df["data"] = pd.to_datetime(df["data"], errors="coerce")
    df = df.dropna(subset=["data"]).copy()
    for c in ("nivel_estoque", "unidades_vendidas", "preco", "desconto"):
        df[c] = pd.to_numeric(df[c], errors="coerce").fillna(0)
    df["categoria"] = df["categoria"].fillna("Sem categoria")
    df["sazonalidade"] = df["sazonalidade"].fillna("Não informado")
    df["faturamento"] = (
        df["unidades_vendidas"] * df["preco"] * (1 - df["desconto"].clip(0, 100) / 100)
    )
    return df.reset_index(drop=True)


@st.cache_data(ttl=86400, show_spinner=False)
def _historico_fechado(loja: str, hoje_str: str) -> pd.DataFrame:
    linhas = paginar(lambda: (
        supabase.table(TABELA)
        .select(COLUNAS_HIST)
        .eq("id_loja", loja)
        .lt("data", hoje_str)
        .order("data")
        .order("id_produto")
    ))
    return _tratar_historico(linhas)


@st.cache_data(ttl=30, show_spinner=False)
def _historico_hoje(loja: str, hoje_str: str) -> pd.DataFrame:
    linhas = paginar(lambda: (
        supabase.table(TABELA)
        .select(COLUNAS_HIST)
        .eq("id_loja", loja)
        .eq("data", hoje_str)
        .order("id_produto")
    ))
    return _tratar_historico(linhas)


def carregar_historico_loja(loja: str) -> pd.DataFrame:
    h = hoje().isoformat()
    partes = [p for p in (_historico_fechado(loja, h), _historico_hoje(loja, h))
              if not p.empty]
    if not partes:
        return pd.DataFrame()
    return pd.concat(partes, ignore_index=True)

def filtrar_historico(df: pd.DataFrame, produtos: list[str],
                      inicio: date, fim: date) -> pd.DataFrame:
    mask = (df["data"] >= pd.Timestamp(inicio)) & (df["data"] <= pd.Timestamp(fim))
    if produtos:
        mask &= df["id_produto"].isin(produtos)
    return df[mask]


def formatar_brl(valor: float) -> str:
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
