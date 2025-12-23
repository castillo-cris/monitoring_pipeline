# analyses/dashboards/dashboard.py
import streamlit as st
import pandas as pd
import plotly.express as px
import os

CANDIDATE_COLORS = {
    "Juan Daniel Oviedo": "#1f77b4",       # azul claro
    "María Fernanda Cabal": "#d62728",     # rojo
    "Juan Manuel Galán": "#ff7f0e",        # naranja
    "Paloma Valencia": "#e377c2",          # rosa
    "Sergio Fajardo": "#2ca02c",           # verde
    "Iván Cepeda": "#98df8a",              # verde claro
    "Daniel Quintero": "#9467bd",          # púrpura
    "David Luna": "#bcbd22",               # amarillo oliva
    "Mauricio Cárdenas": "#7f7f7f",        # gris
    "Vicky Dávila": "#17becf",             # azul oscuro
    "Abelardo de la Espriella": "#8c564b"  # marrón
}

st.set_page_config(page_title="Monitoreo Electoral", layout="wide")
st.title("📊 Monitoreo Electoral")

def latest_csv(dir_path: str):
    files = [f for f in os.listdir(dir_path) if f.endswith(".csv")]
    if not files:
        return None
    files.sort()
    return os.path.join(dir_path, files[-1])

# ───────────────────────────────────────────────
# Noticias
# ───────────────────────────────────────────────
news_path = latest_csv("data/news_rss")
if news_path:
    news_df = pd.read_csv(news_path)
    st.subheader("📰 Noticias recientes")

    # Filtros interactivos
    with st.expander("Filtrar noticias"):
        tema_sel = st.multiselect("Filtrar por tema", options=sorted(news_df["tema"].dropna().unique()))
        prob_sel = st.multiselect("Filtrar por problemática", options=sorted(news_df["problemática"].dropna().unique()))
        cand_sel = st.multiselect("Filtrar por candidato", options=sorted(set(sum(news_df["candidatos"].dropna().apply(eval).tolist(), []))))

        filtered_df = news_df.copy()
        if tema_sel:
            filtered_df = filtered_df[filtered_df["tema"].isin(tema_sel)]
        if prob_sel:
            filtered_df = filtered_df[filtered_df["problemática"].isin(prob_sel)]
        if cand_sel:
            filtered_df = filtered_df[filtered_df["candidatos"].apply(lambda x: any(c in str(x) for c in cand_sel))]

    # Tabla principal
    cols = [c for c in ["fecha","titular","tema","problemática","candidatos","sentimiento","link","fuente"] if c in filtered_df.columns]
    st.dataframe(filtered_df[cols], use_container_width=True)

    # Gráfico de temas
    if "tema" in filtered_df.columns:
        fig_tema = px.histogram(filtered_df, x="tema", title="Distribución de Temas")
        st.plotly_chart(fig_tema, use_container_width=True)

    # Gráfico de problemáticas
    if "problemática" in filtered_df.columns:
        fig_prob = px.histogram(filtered_df, x="problemática", title="Distribución de Problemáticas")
        st.plotly_chart(fig_prob, use_container_width=True)

    # Gráfico de sentimiento
    if "sentimiento" in filtered_df.columns:
        fig_sent = px.histogram(filtered_df, x="sentimiento", title="Distribución de Sentimiento")
        st.plotly_chart(fig_sent, use_container_width=True)

else:
    st.warning("⚠️ No se encontraron archivos de noticias en data/news_rss")

# ───────────────────────────────────────────────
# Google Trends
# ───────────────────────────────────────────────
trends_path = latest_csv("data/google_trends")
if trends_path:
    trends_df = pd.read_csv(trends_path)
    st.subheader("📈 Interés en Google Trends")

    if "date" in trends_df.columns:
        y_cols = [c for c in trends_df.columns if c not in ("date",)]
        if y_cols:
            # Selector de candidatos
            selected = st.multiselect("Seleccionar candidatos para visualizar", options=y_cols, default=y_cols[:5])
            fig_trends = px.line(trends_df, x="date", y=selected, title="Interés por candidatos en Google", markers=True, color_discrete_map=CANDIDATE_COLORS)
            fig_trends.update_layout(height=500, legend_title_text="Candidatos", xaxis_title="Fecha", yaxis_title="Interés relativo")
            st.plotly_chart(fig_trends, use_container_width=True)

            # Gráfico de área apilada
            fig_area = px.area(trends_df, x="date", y=selected, title="Proporción de interés por candidato",  color_discrete_map=CANDIDATE_COLORS
)
            st.plotly_chart(fig_area, use_container_width=True)
        else:
            st.info("No hay columnas de keywords para graficar.")
    else:
        st.info("El archivo de Trends no contiene columna 'date'.")
else:
    st.warning("⚠️ No se encontraron archivos de Trends en data/google_trends")