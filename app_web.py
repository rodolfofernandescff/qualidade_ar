"""
╔════════════════════════════════════════════════════════════════════════════╗
║         MONITOR DE QUALIDADE DO AR — INTERFACE WEB (STREAMLIT)            ║
║            Consumindo a API de Poluição do OpenWeatherMap                 ║
╚════════════════════════════════════════════════════════════════════════════╝
"""

import os
import requests
import streamlit as st
from dotenv import load_dotenv

# ─────────────────────────────────────────────────────────────────────────────
# CONFIGURAÇÃO DA PÁGINA  (deve ser a PRIMEIRA chamada Streamlit do arquivo)
# ─────────────────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Monitor de Qualidade do Ar",
    page_icon="🌍",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ─────────────────────────────────────────────────────────────────────────────
# CSS PERSONALIZADO — visual premium
# ─────────────────────────────────────────────────────────────────────────────
st.markdown(
    """
    <style>
        /* ── Importa fonte moderna ── */
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

        html, body, [class*="css"] {
            font-family: 'Inter', sans-serif;
        }

        /* ── Fundo geral Clean ── */
        .stApp {
            background-color: #ffffff;
            color: #1e293b;
        }
        
        /* Remove paddings extras do Streamlit */
        .block-container {
            padding-top: 2rem !important;
            padding-bottom: 2rem !important;
            max-width: 900px !important;
        }

        /* ── Cabeçalho (Mais ao topo) ── */
        .hero-header {
            text-align: center;
            padding: 0 1rem 1.5rem 1rem; /* Padding superior zerado */
        }
        .hero-title {
            font-size: clamp(1.8rem, 5vw, 2.5rem);
            font-weight: 800;
            color: #0f172a;
            margin-bottom: 0.2rem;
            letter-spacing: -0.03em;
        }
        .hero-subtitle {
            font-size: 0.95rem;
            color: #64748b;
            font-weight: 400;
        }

        /* ── Formulário de Busca Compacto ── */
        .stForm {
            border: none !important;
            padding: 0 !important;
            background: transparent !important;
        }
        
        /* ── CORREÇÃO DE ALINHAMENTO VERTICAL ── */
        [data-testid="stHorizontalBlock"] {
            align-items: flex-end !important;
        }

        /* ── Campo de texto ── */
        .stTextInput > div > div > input {
            background-color: #f1f5f9 !important;
            color: #000000 !important;
            border: 2px solid #e2e8f0 !important;
            border-radius: 12px !important;
            padding: 0.6rem 1rem !important;
            font-size: 1rem !important;
            font-weight: 500 !important;
        }
        .stTextInput label {
            color: #475569 !important;
            font-weight: 700 !important;
            font-size: 0.85rem !important;
            margin-bottom: 0.4rem !important;
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }

        /* ── Botão (Lado a lado) ── */
        .stButton > button {
            background-color: #0f172a !important;
            color: #ffffff !important;
            border-radius: 12px !important;
            height: 48px !important; /* Altura fixa para alinhar com o input */
            padding: 0 1.5rem !important;
            font-weight: 600 !important;
            width: 100% !important;
            border: none !important;
            transition: all 0.2s ease !important;
        }
        .stButton > button:hover {
            background-color: #334155 !important;
            transform: translateY(-1px);
        }

        /* ── Cards AQI ── */
        .aqi-card {
            border-radius: 20px;
            padding: 1.5rem;
            text-align: center;
            box-shadow: 0 10px 20px rgba(0, 0, 0, 0.04);
            border: 1px solid rgba(0,0,0,0.05);
        }
        .aqi-number {
            font-size: 4rem;
            font-weight: 800;
            line-height: 1;
            margin: 0.3rem 0;
        }
        .aqi-label {
            font-size: 1.1rem;
            font-weight: 700;
        }

        /* ── Cores AQI ── */
        .aqi-good      { background: #f0fdf4; color: #166534; border-color: #bbf7d0; }
        .aqi-fair      { background: #fefce8; color: #854d0e; border-color: #fef08a; }
        .aqi-moderate  { background: #fff7ed; color: #9a3412; border-color: #ffedd5; }
        .aqi-poor      { background: #fef2f2; color: #991b1b; border-color: #fee2e2; }
        .aqi-very-poor { background: #faf5ff; color: #6b21a8; border-color: #f3e8ff; }

        /* ── Card Recomendação ── */
        .rec-card {
            border-radius: 20px;
            padding: 1.5rem;
            background: #ffffff;
            border: 1px solid #e2e8f0;
            height: 100%;
        }
        .rec-card h4 {
            color: #94a3b8;
            font-size: 0.7rem;
            font-weight: 800;
            text-transform: uppercase;
            margin-bottom: 0.5rem;
        }
        .rec-card p { color: #1e293b; font-size: 0.95rem; line-height: 1.5; margin: 0; }

        /* ── Métricas ── */
        div[data-testid="metric-container"] {
            background: #f8fafc !important;
            border: 1px solid #e2e8f0 !important;
            border-radius: 12px !important;
            padding: 0.8rem !important;
        }

        /* ── Responsividade total ── */
        @media (max-width: 640px) {
            [data-testid="column"] {
                width: 100% !important;
                flex: 1 1 100% !important;
                margin-bottom: 0.8rem;
            }
            .stButton > button { height: 50px !important; }
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# ─────────────────────────────────────────────────────────────────────────────
# CONSTANTES — mesma lógica do monitor_qualidade.py
# ─────────────────────────────────────────────────────────────────────────────
API_BASE_URL = "https://api.openweathermap.org/data/2.5/air_pollution"
GEOCODE_URL  = "https://api.openweathermap.org/geo/1.0/direct"
REQUEST_TIMEOUT = 8

AQI_CATEGORIES = {
    1: {"categoria": "Excelente ✨", "descricao": "A qualidade do ar é satisfatória",                        "cor": "#43e97b", "css_class": "aqi-good"},
    2: {"categoria": "Bom 👍",        "descricao": "A qualidade do ar é aceitável",                          "cor": "#a8c400", "css_class": "aqi-fair"},
    3: {"categoria": "Moderado ⚠️",   "descricao": "Alguns grupos podem sentir efeitos à saúde",            "cor": "#e8a013", "css_class": "aqi-moderate"},
    4: {"categoria": "Ruim ❌",        "descricao": "Risco à saúde, especialmente para grupos sensíveis",   "cor": "#e03030", "css_class": "aqi-poor"},
    5: {"categoria": "Muito Ruim 🚨",  "descricao": "Recomenda-se evitar atividades ao ar livre",           "cor": "#9c27b0", "css_class": "aqi-very-poor"},
}

HEALTH_RECOMMENDATIONS = {
    1: "Qualidade ideal! Perfeito para atividades ao ar livre, exercício físico e recreação sem nenhuma restrição.",
    2: "Boa qualidade. Atividades ao ar livre ainda são saudáveis para a grande maioria das pessoas.",
    3: "Qualidade moderada. Pessoas com problemas respiratórios devem limitar atividades físicas intensas ao ar livre.",
    4: "Qualidade ruim. Recomenda-se evitar atividades físicas ao ar livre. Grupos sensíveis devem permanecer em casa.",
    5: "Qualidade muito ruim! Toda a população deve evitar atividades ao ar livre. Use máscara se for necessário sair.",
}

POLLUTANTS_CONFIG = [
    ("pm2_5", "PM2.5",  "Partículas Finas"),
    ("pm10",  "PM10",   "Partículas Grossas"),
    ("no2",   "NO₂",    "Dióxido de Nitrogênio"),
    ("so2",   "SO₂",    "Dióxido de Enxofre"),
    ("o3",    "O₃",     "Ozônio"),
    ("co",    "CO",     "Monóxido de Carbono"),
]

# ─────────────────────────────────────────────────────────────────────────────
# CARREGAMENTO DA CHAVE DE API
# ─────────────────────────────────────────────────────────────────────────────
env_path = os.path.join(os.path.dirname(__file__), ".env")
load_dotenv(env_path)
API_KEY = os.getenv("OPENWEATHER_API_KEY")

# ─────────────────────────────────────────────────────────────────────────────
# FUNÇÕES AUXILIARES
# ─────────────────────────────────────────────────────────────────────────────

def obter_coordenadas_cidade(nome_cidade: str, api_key: str):
    """Retorna (lat, lon, nome_oficial) ou levanta RuntimeError."""
    params = {"q": nome_cidade, "limit": 1, "appid": api_key}
    try:
        resp = requests.get(GEOCODE_URL, params=params, timeout=REQUEST_TIMEOUT)
        resp.raise_for_status()
    except requests.exceptions.Timeout:
        raise RuntimeError("⏱️ A requisição de geocodificação expirou. Verifique sua conexão.")
    except requests.exceptions.ConnectionError:
        raise RuntimeError("🔌 Sem conexão com a internet. Verifique sua rede.")
    except requests.exceptions.HTTPError as e:
        if resp.status_code == 401:
            raise RuntimeError("🔑 Chave de API inválida ou expirada! Confira o arquivo `.env`.")
        raise RuntimeError(f"Erro HTTP {resp.status_code}: {e}")

    dados = resp.json()
    if not dados:
        raise RuntimeError(f"🔍 Cidade **{nome_cidade}** não encontrada. Tente incluir o país, ex: `Paris, FR`.")

    lat  = dados[0]["lat"]
    lon  = dados[0]["lon"]
    nome = dados[0].get("local_names", {}).get("pt") or dados[0].get("name", nome_cidade)
    pais = dados[0].get("country", "")
    return lat, lon, f"{nome}, {pais}" if pais else nome


def obter_dados_qualidade_ar(lat: float, lon: float, api_key: str) -> dict:
    """Retorna o JSON cru da API ou levanta RuntimeError."""
    params = {"lat": lat, "lon": lon, "appid": api_key}
    try:
        resp = requests.get(API_BASE_URL, params=params, timeout=REQUEST_TIMEOUT)
        resp.raise_for_status()
    except requests.exceptions.Timeout:
        raise RuntimeError("⏱️ A API de qualidade do ar não respondeu a tempo.")
    except requests.exceptions.ConnectionError:
        raise RuntimeError("🔌 Sem conexão com a internet.")
    except requests.exceptions.HTTPError as e:
        if resp.status_code == 401:
            raise RuntimeError("🔑 Chave de API inválida ou expirada!")
        elif resp.status_code == 429:
            raise RuntimeError("🚦 Limite de requisições atingido. Aguarde alguns minutos.")
        raise RuntimeError(f"Erro HTTP {resp.status_code}: {e}")

    dados = resp.json()
    if "list" not in dados or not dados["list"]:
        raise RuntimeError("A API retornou uma resposta sem dados de qualidade do ar.")
    return dados


# ─────────────────────────────────────────────────────────────────────────────
# CABEÇALHO HERO
# ─────────────────────────────────────────────────────────────────────────────
st.markdown(
    """
    <div class="hero-header">
        <div class="hero-title">🌍 Monitor de Qualidade do Ar</div>
        <div class="hero-subtitle">
            Dados em tempo real da API OpenWeatherMap · AQI + 6 poluentes · Alertas de saúde personalizados
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ─────────────────────────────────────────────────────────────────────────────
# AVISO CRÍTICO: chave de API ausente
# ─────────────────────────────────────────────────────────────────────────────
if not API_KEY:
    st.error(
        "**🔑 Chave de API não encontrada!**\n\n"
        "Crie um arquivo `.env` na raiz do projeto com o conteúdo:\n"
        "```\nOPENWEATHER_API_KEY=sua_chave_aqui\n```\n"
        "Obtenha sua chave gratuitamente em [openweathermap.org](https://openweathermap.org/api/air-pollution)."
    )
    st.stop()

# ─────────────────────────────────────────────────────────────────────────────
# FORMULÁRIO DE BUSCA
# ─────────────────────────────────────────────────────────────────────────────
with st.form(key="search_form"):
    col_input, col_btn = st.columns([3, 1])
    with col_input:
        cidade_input = st.text_input(
            "🏙️ Nome da cidade",
            placeholder="Digite ex: São Paulo, Paris...",
        )
    with col_btn:
        submitted = st.form_submit_button("🔍 Analisar")

# ─────────────────────────────────────────────────────────────────────────────
# PROCESSAMENTO E EXIBIÇÃO DOS RESULTADOS
# ─────────────────────────────────────────────────────────────────────────────
if submitted:
    cidade = cidade_input.strip()

    if not cidade:
        st.warning("⚠️ Por favor, digite o nome de uma cidade antes de continuar.")
        st.stop()

    # ── Spinner enquanto busca ──
    with st.spinner(f"🛰️ Consultando dados para **{cidade}**..."):
        try:
            lat, lon, nome_oficial = obter_coordenadas_cidade(cidade, API_KEY)
            dados = obter_dados_qualidade_ar(lat, lon, API_KEY)
        except RuntimeError as err:
            st.error(str(err))
            st.stop()

    # ── Extrai valores da resposta ──
    item       = dados["list"][0]
    aqi        = item["main"]["aqi"]
    poluentes  = item.get("components", {})
    info       = AQI_CATEGORIES.get(aqi, AQI_CATEGORIES[3])
    recomendacao = HEALTH_RECOMMENDATIONS.get(aqi, "Dados indisponíveis.")

    # ─────────────────────────────────────────────────
    # LINHA 1: Card AQI  +  Card Recomendação
    # ─────────────────────────────────────────────────
    col_aqi, col_info = st.columns([1, 1.6], gap="medium")

    with col_aqi:
        st.markdown(
            f"""
            <div class="aqi-card {info['css_class']}">
                <div style="font-size:0.85rem;font-weight:600;letter-spacing:0.1em;opacity:0.8;">
                    ÍNDICE DE QUALIDADE DO AR
                </div>
                <div class="aqi-number">{aqi}</div>
                <div class="aqi-label">{info['categoria']}</div>
                <div class="aqi-desc">{info['descricao']}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col_info:
        st.markdown(
            f"""
            <div class="rec-card">
                <h4>📍 Localização</h4>
                <p style="font-size:1.15rem;font-weight:700;color:#e8f0fe;margin-bottom:0.8rem;">
                    {nome_oficial}
                </p>
                <h4>💊 Recomendação de Saúde</h4>
                <p>{recomendacao}</p>
                <p class="coords">🌐 Lat {lat:.4f} · Lon {lon:.4f}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # ─────────────────────────────────────────────────
    # MÉTRICAS DE POLUENTES
    # ─────────────────────────────────────────────────
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown(
        "<h3 style='color:#b0c4ff;font-size:1rem;font-weight:700;"
        "letter-spacing:0.08em;text-transform:uppercase;margin-bottom:0.4rem;'>"
        "📊 Concentração de Poluentes <span style='font-weight:300;font-size:0.85rem;"
        "color:#5a6580;'>(µg/m³)</span></h3>",
        unsafe_allow_html=True,
    )

    cols = st.columns(3)
    for idx, (chave, sigla, nome_desc) in enumerate(POLLUTANTS_CONFIG):
        valor = poluentes.get(chave)
        if valor is not None:
            cols[idx % 3].metric(
                label=f"{sigla} — {nome_desc}",
                value=f"{valor:.2f} µg/m³",
            )

# ─────────────────────────────────────────────────────────────────────────────
# ESTADO INICIAL (nenhuma busca realizada ainda)
# ─────────────────────────────────────────────────────────────────────────────
if not submitted:
    st.markdown(
        """
        <div style="text-align:center;padding:2.5rem 1rem;color:#4a5580;">
            <div style="font-size:3.5rem;margin-bottom:0.8rem;">🏙️</div>
            <div style="font-size:1.1rem;font-weight:500;color:#6a7ab0;">
                Digite o nome de uma cidade acima e clique em <strong style="color:#43e97b;">Analisar</strong>
            </div>
            <div style="font-size:0.88rem;margin-top:0.5rem;color:#3a4460;">
                Suporte a cidades do mundo todo · Dados atualizados em tempo real
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ─────────────────────────────────────────────────────────────────────────────
# RODAPÉ
# ─────────────────────────────────────────────────────────────────────────────
st.markdown(
    """
    <div class="footer">
        ⚡ Dados em tempo real fornecidos pela
        <a href="https://openweathermap.org/api/air-pollution" target="_blank">
        API Air Pollution do OpenWeatherMap</a>.
        Atualizado continuamente · Escala AQI de 1 (Excelente) a 5 (Muito Ruim).
    </div>
    """,
    unsafe_allow_html=True,
)
