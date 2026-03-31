import streamlit as st
import base64
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOGO_PATH = os.path.join(BASE_DIR, "logo.png")

# ─────────────────────────────────────────────
# CONFIG
# ─────────────────────────────────────────────

PASSWORD     = "2031"
APP_NAME     = "Arena Ice"
APP_SUBTITLE = "Sistema de Precificacao"
    
ACCENT       = "#1d6aff"
ACCENT_H     = "#0d4fd4"
SUCCESS      = "#0ea86e"
SUCCESS_H    = "#0b8f5c"

# ─────────────────────────────────────────────
# PRICING DATA
# ─────────────────────────────────────────────

ESPACO = [
    {"label": "Ate 20 pessoas", "value": 400.0},
    {"label": "Ate 30 pessoas", "value": 600.0},
    {"label": "Ate 40 pessoas", "value": 800.0},
    {"label": "Ate 50 pessoas", "value": 1000.0},
]

RECREACAO = [
    {"label": "Ate 15 criancas", "value": 400.0},
    {"label": "Ate 25 criancas", "value": 550.0},
    {"label": "Ate 40 criancas", "value": 700.0},
]

CUSTOS_FIXOS = {
    "Som e iluminacao": 700.0,
    "Limpeza": 150.0,
    "Monitoria": 200.0,
    "Poltrona": 300.0,
    "Controlador de acesso": 200.0,
}

PATINACAO = {
    "Compartilhada": 79.9,
    "Exclusiva": 5000.0,
}

POCKET_UNIT = 69.9
COMPARTILHADA_UNIT = 79.9

TRANSBORDO = [
    {"label": "Ate 20 pessoas", "base": 150.0, "extra": 600.0},
    {"label": "Ate 30 pessoas", "base": 250.0, "extra": 700.0},
    {"label": "Ate 40 pessoas", "base": 450.0, "extra": 200.0},
    {"label": "50 pessoas",     "base": 600.0, "extra": 2400.0},
]

# ─────────────────────────────────────────────
# HELPERS
# ─────────────────────────────────────────────

def fmt(value: float) -> str:
    return f"R$ {value:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

def get_logo_b64() -> str:
    try:
        with open(LOGO_PATH, "rb") as f:
            return base64.b64encode(f.read()).decode()
    except FileNotFoundError:
        return ""

# ─────────────────────────────────────────────
# CSS
# ─────────────────────────────────────────────

def inject_css():
    st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap');

html, body, [class*="css"] {{ font-family: 'Inter', sans-serif !important; }}
#MainMenu, footer, header {{ visibility: hidden; }}
section[data-testid="stSidebar"] {{ display: none !important; }}

.stApp {{
    background:
        radial-gradient(ellipse 60% 50% at 10% 0%, {ACCENT}20 0%, transparent 70%),
        radial-gradient(ellipse 50% 40% at 90% 100%, {SUCCESS}12 0%, transparent 70%),
        radial-gradient(ellipse 40% 30% at 70% 20%, rgba(120,80,255,0.10) 0%, transparent 60%),
        linear-gradient(160deg, #060d1f 0%, #0b1a3a 55%, #071228 100%);
    min-height: 100vh;
}}
.block-container {{
    padding-top: 0 !important;
    padding-bottom: 100px !important;
    max-width: 100% !important;
    padding-left: 3rem !important;
    padding-right: 3rem !important;
}}
h1,h2,h3 {{ font-family: 'Plus Jakarta Sans', sans-serif !important; color: #e8f0fe !important; }}

label, .stTextInput label, .stNumberInput label,
.stSelectbox label, .stCheckbox label {{
    color: #7bafd4 !important;
    font-size: 0.71rem !important;
    font-weight: 600 !important;
    letter-spacing: 0.08em !important;
    text-transform: uppercase !important;
}}
.stTextInput input, .stNumberInput input, [data-baseweb="input"] input {{
    background: rgba(255,255,255,0.05) !important;
    border: 1px solid rgba(255,255,255,0.12) !important;
    border-radius: 10px !important;
    color: #e8f0fe !important;
    -webkit-text-fill-color: #e8f0fe !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 0.9rem !important;
    box-shadow: inset 0 1px 3px rgba(0,0,0,0.15) !important;
    transition: border-color 0.18s, box-shadow 0.18s !important;
}}
.stTextInput input:focus, [data-baseweb="input"] input:focus {{
    border-color: {ACCENT} !important;
    box-shadow: 0 0 0 3px {ACCENT}22, inset 0 1px 3px rgba(0,0,0,0.1) !important;
}}
.stTextInput input::placeholder {{ color: #4a6a9a !important; opacity: 0.6 !important; }}
[data-baseweb="select"] > div {{
    background: rgba(255,255,255,0.05) !important;
    border: 1px solid rgba(255,255,255,0.12) !important;
    border-radius: 10px !important;
    color: #e8f0fe !important;
    box-shadow: inset 0 1px 3px rgba(0,0,0,0.15) !important;
}}
[data-baseweb="select"] span, [data-baseweb="select"] div,
[data-baseweb="select"] input, [data-baseweb="base-input"],
[data-baseweb="base-input"] > div, [data-baseweb="base-input"] input,
[data-baseweb="base-input"] span, [data-baseweb="input"] div,
[data-baseweb="input"] span {{
    color: #e8f0fe !important;
    -webkit-text-fill-color: #e8f0fe !important;
    background: transparent !important;
}}
.stNumberInput button {{ color: #e8f0fe !important; }}
[data-baseweb="menu"] li {{ background: #0b1a3a !important; color: #e8f0fe !important; }}
[data-baseweb="option"]:hover {{ background: {ACCENT}18 !important; }}
.stCheckbox label {{ text-transform: none !important; font-size: 0.85rem !important; letter-spacing: 0 !important; color: #a8c4f0 !important; }}

/* Buttons */
.stButton button[kind="primary"] {{
    background: linear-gradient(135deg, {ACCENT} 0%, {ACCENT_H} 100%) !important;
    border: none !important; border-radius: 10px !important;
    color: #fff !important; font-family: 'Inter', sans-serif !important;
    font-size: 0.88rem !important; font-weight: 600 !important;
    transition: all 0.2s ease !important;
    box-shadow: 0 4px 20px {ACCENT}55, inset 0 1px 0 rgba(255,255,255,0.2) !important;
}}
.stButton button[kind="primary"]:hover {{
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 32px {ACCENT}77 !important;
}}
.stButton button[kind="secondary"] {{
    background: rgba(255,255,255,0.06) !important;
    border: 1px solid rgba(255,255,255,0.12) !important;
    border-radius: 10px !important; color: #a8c4f0 !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 0.88rem !important; font-weight: 500 !important;
    transition: all 0.2s ease !important;
    box-shadow: inset 0 1px 0 rgba(255,255,255,0.06) !important;
}}
.stButton button[kind="secondary"]:hover {{
    background: rgba(255,255,255,0.10) !important;
    border-color: rgba(255,255,255,0.22) !important;
    color: #e8f0fe !important; transform: translateY(-1px) !important;
}}

hr {{ border-color: rgba(255,255,255,0.07) !important; margin: 0 !important; }}
.stCaption {{ color: #4a6a9a !important; font-size: 0.73rem !important; }}
.stSpinner > div {{ border-top-color: {ACCENT} !important; }}
.stAlert {{ border-radius: 14px !important; border: none !important; }}

/* Top bar */
.top-bar {{
    display: flex; align-items: center; justify-content: space-between;
    padding: 16px 24px; margin: 0 -3rem 32px;
    background: linear-gradient(180deg, rgba(255,255,255,0.07) 0%, rgba(255,255,255,0.03) 100%);
    border-bottom: 1px solid rgba(255,255,255,0.10);
    box-shadow: inset 0 1px 0 rgba(255,255,255,0.10), 0 4px 32px rgba(0,0,0,0.20);
}}
.top-bar-left {{ display:flex; align-items:center; gap:12px; }}
.top-bar-name {{ font-family:'Plus Jakarta Sans',sans-serif; font-size:1rem; font-weight:700; color:#e8f0fe; margin:0; }}
.top-bar-sub {{ font-size:0.7rem; color:#4a6a9a; margin:2px 0 0; letter-spacing:0.05em; text-transform:uppercase; font-weight:500; }}

/* Cards */
.glass-card {{
    background: linear-gradient(145deg, rgba(255,255,255,0.09) 0%, rgba(255,255,255,0.04) 50%, rgba(255,255,255,0.02) 100%);
    border: 1px solid rgba(255,255,255,0.10);
    border-radius: 16px; padding: 24px;
    box-shadow: inset 0 1px 0 rgba(255,255,255,0.12), inset 0 -1px 0 rgba(0,0,0,0.15), 0 8px 40px rgba(0,0,0,0.25);
    position: relative; overflow: hidden; margin-bottom: 16px;
}}
.glass-card::before {{
    content: ''; position: absolute;
    top: 0; left: 0; right: 0; height: 1px;
    background: linear-gradient(90deg, transparent, rgba(255,255,255,0.2), transparent);
}}
.card-title {{
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 0.72rem; font-weight: 700;
    letter-spacing: 0.12em; text-transform: uppercase;
    color: #7bafd4; margin: 0 0 16px;
    display: flex; align-items: center; gap: 8px;
}}
.card-icon {{
    display:inline-flex; align-items:center; justify-content:center;
    width:24px; height:24px;
    background: {ACCENT}20; border: 1px solid {ACCENT}40;
    border-radius:7px; font-size:0.8rem;
}}

/* Result panel */
.result-panel {{
    background: linear-gradient(145deg, rgba(14,168,110,0.12) 0%, rgba(14,168,110,0.04) 100%);
    border: 1.5px solid {SUCCESS}50;
    border-radius: 16px; padding: 28px 32px;
    position: relative; overflow: hidden;
    box-shadow: inset 0 1px 0 rgba(255,255,255,0.10), 0 12px 40px rgba(0,0,0,0.2);
}}
.result-panel::before {{
    content:''; position:absolute;
    top:0;left:0;right:0;height:2px;
    background:linear-gradient(90deg,{SUCCESS},{ACCENT});
    border-radius:16px 16px 0 0;
}}
.result-panel::after {{
    content:''; position:absolute; inset:0;
    background:radial-gradient(ellipse at 50% 0%, {SUCCESS}14 0%, transparent 65%);
    pointer-events:none;
}}
.result-total {{
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 2.6rem; font-weight: 800;
    color: #e8f0fe; margin: 0;
    letter-spacing: -0.03em;
    position: relative; z-index: 1;
}}
.result-label {{
    font-size: 0.72rem; font-weight: 600;
    letter-spacing: 0.1em; text-transform: uppercase;
    color: {SUCCESS}; margin: 0 0 8px;
    position: relative; z-index: 1;
}}
.result-breakdown {{
    margin-top: 20px; border-top: 1px solid rgba(255,255,255,0.08);
    padding-top: 16px; position: relative; z-index: 1;
}}
.breakdown-row {{
    display: flex; justify-content: space-between; align-items: center;
    padding: 5px 0;
    font-size: 0.83rem; color: #a8c4f0;
    border-bottom: 1px solid rgba(255,255,255,0.04);
}}
.breakdown-row:last-child {{ border-bottom: none; }}
.breakdown-label {{ color: #6a8ab0; }}
.breakdown-value {{ font-weight: 600; color: #e8f0fe; }}

/* Login */
.login-outer {{ display:flex; flex-direction:column; align-items:center; justify-content:center; min-height:80vh; padding:0 0 80px; }}
.login-logo {{ text-align:center; margin-bottom:28px; }}
.login-card {{
    background: linear-gradient(145deg, rgba(255,255,255,0.10) 0%, rgba(255,255,255,0.05) 50%, rgba(255,255,255,0.02) 100%);
    border: 1px solid rgba(255,255,255,0.12); border-radius:20px;
    padding:36px 32px 28px; width:100%;
    box-shadow: inset 0 1px 0 rgba(255,255,255,0.15), inset 0 -1px 0 rgba(0,0,0,0.1), 0 32px 80px rgba(0,0,0,0.35);
    position:relative; overflow:hidden;
}}
.login-card::before {{
    content:''; position:absolute; top:0;left:0;right:0;height:1px;
    background:linear-gradient(90deg,transparent,rgba(255,255,255,0.3),transparent);
}}
.login-title {{ font-family:'Plus Jakarta Sans',sans-serif; font-size:1.4rem; font-weight:800; color:#e8f0fe; text-align:center; margin:0 0 4px; }}
.login-sub {{ font-size:0.8rem; color:#4a6a9a; text-align:center; margin:0 0 24px; }}

/* Sticky footer */
.sticky-footer {{
    position:fixed; bottom:0;left:0;right:0; z-index:999;
    background:rgba(6,13,31,0.85);
    border-top:1px solid rgba(255,255,255,0.08);
    padding:10px 40px; display:flex; align-items:center; gap:16px;
    box-shadow:0 -4px 24px rgba(0,0,0,0.2);
}}
.footer-sair-btn {{
    background:rgba(255,255,255,0.06); border:1px solid rgba(255,255,255,0.12);
    border-radius:8px; color:#a8c4f0;
    font-family:'Inter',sans-serif; font-size:0.78rem; font-weight:500;
    padding:6px 14px; transition:all 0.18s; text-decoration:none; white-space:nowrap;
}}
.footer-sair-btn:hover {{ background:rgba(255,255,255,0.10); color:#e8f0fe; }}

/* Page title */
.page-title {{ font-family:'Plus Jakarta Sans',sans-serif; font-size:1.75rem; font-weight:800; color:#e8f0fe; margin:0 0 4px; letter-spacing:-0.02em; }}
.page-sub {{ font-size:0.85rem; color:#4a6a9a; margin:0 0 32px; }}

/* Divider line */
.section-divider {{
    height:1px; background:rgba(255,255,255,0.07);
    margin:8px 0 24px; border:none;
}}
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# BOOTSTRAP
# ─────────────────────────────────────────────

st.set_page_config(
    page_title=f"{APP_NAME} — Precificacao",
    page_icon="💎",
    layout="wide",
)

LOGO_B64 = get_logo_b64()

if "theme" not in st.session_state:
    st.session_state.theme = "dark"
if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

if st.query_params.get("sair") == "1":
    st.session_state.clear()
    st.query_params.clear()
    st.rerun()

inject_css()

# ─────────────────────────────────────────────
# PASSWORD GATE
# ─────────────────────────────────────────────

if not st.session_state.authenticated:
    _, col, _ = st.columns([1, 1.2, 1])
    with col:
        st.markdown("<div style='height:10vh'></div>", unsafe_allow_html=True)
        if LOGO_B64:
            st.markdown(f"""<div class="login-logo">
                <img src="data:image/png;base64,{LOGO_B64}" style="max-width:150px;width:100%;"/>
            </div>""", unsafe_allow_html=True)
        else:
            st.markdown(f"""<div class="login-logo">
                <span style="font-family:'Plus Jakarta Sans',sans-serif;font-size:1.6rem;font-weight:800;color:#e8f0fe;">
                    {APP_NAME}
                </span>
            </div>""", unsafe_allow_html=True)

        st.markdown(f"""<div class="login-card">
            <p class="login-title">Bem-vindo</p>
            <p class="login-sub">{APP_SUBTITLE}</p>
        </div>""", unsafe_allow_html=True)

        pw = st.text_input("Senha", type="password", placeholder="Digite sua senha",
                           label_visibility="collapsed")
        st.markdown("<div style='height:6px'></div>", unsafe_allow_html=True)
        if st.button("Entrar  →", use_container_width=True, type="primary"):
            if pw == PASSWORD:
                st.session_state.authenticated = True
                st.rerun()
            elif pw:
                st.error("Senha incorreta.")
    st.stop()

# ─────────────────────────────────────────────
# STICKY FOOTER
# ─────────────────────────────────────────────

logo_html = (
    f'<img src="data:image/png;base64,{LOGO_B64}" style="height:28px;opacity:0.9;"/>'
    if LOGO_B64 else
    f'<span style="font-family:Plus Jakarta Sans,sans-serif;font-size:0.85rem;font-weight:700;color:#e8f0fe;">{APP_NAME}</span>'
)
st.markdown(f"""<div class="sticky-footer">
    {logo_html}
    <a href="?sair=1" class="footer-sair-btn" target="_self">🚪 Sair</a>
</div>""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# TOP BAR
# ─────────────────────────────────────────────

tb1, tb2 = st.columns([5, 1])
with tb1:
    logo_top = f'<img src="data:image/png;base64,{LOGO_B64}" style="height:30px;"/>' if LOGO_B64 else ""
    st.markdown(f"""<div class="top-bar">
        <div class="top-bar-left">
            {logo_top}
            <div>
                <p class="top-bar-name">{APP_NAME}</p>
                <p class="top-bar-sub">{APP_SUBTITLE}</p>
            </div>
        </div>
    </div>""", unsafe_allow_html=True)
with tb2:
    st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)
    if st.button("🔄 Resetar", use_container_width=True):
        for k in list(st.session_state.keys()):
            if k not in ("authenticated", "theme"):
                del st.session_state[k]
        st.rerun()

# ─────────────────────────────────────────────
# PAGE HEADER
# ─────────────────────────────────────────────

st.markdown("""
<p class="page-title">Calculadora de Precos</p>
<p class="page-sub">Selecione os servicos e veja o total automaticamente.</p>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# LAYOUT: TWO COLUMNS — CONFIG LEFT, RESULT RIGHT
# ─────────────────────────────────────────────

left, right = st.columns([3, 2], gap="large")

with left:

    # ── ESPACO ──────────────────────────────
    st.markdown("""<div class="glass-card">
        <p class="card-title"><span class="card-icon">🏟️</span> Espaco</p>
    </div>""", unsafe_allow_html=True)

    espaco_labels = ["Nenhum"] + [e["label"] for e in ESPACO]
    espaco_sel = st.selectbox("Opcao de espaco", espaco_labels, key="espaco",
                              label_visibility="collapsed")
    espaco_val = next((e["value"] for e in ESPACO if e["label"] == espaco_sel), 0.0)

    st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)

    # ── RECREACAO ───────────────────────────
    st.markdown("""<div class="glass-card">
        <p class="card-title"><span class="card-icon">🎮</span> Recreacao</p>
    </div>""", unsafe_allow_html=True)

    rec_labels = ["Nenhuma"] + [r["label"] for r in RECREACAO]
    rec_sel = st.selectbox("Opcao de recreacao", rec_labels, key="recreacao",
                           label_visibility="collapsed")
    rec_val = next((r["value"] for r in RECREACAO if r["label"] == rec_sel), 0.0)

    st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)

    # ── PATINACAO ───────────────────────────
    st.markdown("""<div class="glass-card">
        <p class="card-title"><span class="card-icon">⛸️</span> Patinacao</p>
    </div>""", unsafe_allow_html=True)

    pat_tipo = st.selectbox("Tipo de patinacao",
                            ["Nenhuma", "Compartilhada", "Exclusiva"],
                            key="patinacao", label_visibility="collapsed")

    pat_val = 0.0
    pocket_val = 0.0

    if pat_tipo == "Compartilhada":
        n_patinadores = st.number_input("Numero de patinadores",
                                        min_value=0, value=0, step=1,
                                        key="n_patinadores")
        pat_val = COMPARTILHADA_UNIT * n_patinadores

    elif pat_tipo == "Exclusiva":
        pat_val = PATINACAO["Exclusiva"]
        st.caption(f"Pista exclusiva: {fmt(pat_val)}")

    st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)

    # ── POCKET ──────────────────────────────
    st.markdown("""<div class="glass-card">
        <p class="card-title"><span class="card-icon">🎂</span> Pocket Event</p>
    </div>""", unsafe_allow_html=True)

    usar_pocket = st.checkbox("Incluir Pocket Event", key="usar_pocket")
    if usar_pocket:
        n_pocket = st.number_input("Patinadores (Pocket)",
                                   min_value=0, value=0, step=1,
                                   key="n_pocket")
        pocket_val = POCKET_UNIT * n_pocket
        st.caption(f"{n_pocket} × {fmt(POCKET_UNIT)} = {fmt(pocket_val)}")

    st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)

    # ── CUSTOS FIXOS ────────────────────────
    st.markdown("""<div class="glass-card">
        <p class="card-title"><span class="card-icon">📋</span> Custos Fixos</p>
    </div>""", unsafe_allow_html=True)

    custos_selecionados = {}
    cols_cf = st.columns(2)
    for i, (nome, valor) in enumerate(CUSTOS_FIXOS.items()):
        with cols_cf[i % 2]:
            checked = st.checkbox(f"{nome}  —  {fmt(valor)}", key=f"cf_{nome}")
            if checked:
                custos_selecionados[nome] = valor

    custos_val = sum(custos_selecionados.values())

    st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)

    # ── TRANSBORDO ──────────────────────────
    st.markdown("""<div class="glass-card">
        <p class="card-title"><span class="card-icon">🔄</span> Transbordo</p>
    </div>""", unsafe_allow_html=True)

    trans_labels = ["Nenhum"] + [t["label"] for t in TRANSBORDO]
    trans_sel = st.selectbox("Opcao de transbordo", trans_labels, key="transbordo",
                             label_visibility="collapsed")
    trans_item = next((t for t in TRANSBORDO if t["label"] == trans_sel), None)
    trans_val = (trans_item["base"] + trans_item["extra"]) if trans_item else 0.0

    st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)

    # ── ADICIONAL MANUAL ────────────────────
    st.markdown("""<div class="glass-card">
        <p class="card-title"><span class="card-icon">➕</span> Adicional Manual</p>
    </div>""", unsafe_allow_html=True)

    adicional = st.number_input("Valor adicional (R$)", min_value=0.0,
                                value=0.0, step=50.0, format="%.2f",
                                key="adicional", label_visibility="collapsed")

# ─────────────────────────────────────────────
# RIGHT COLUMN — RESULT
# ─────────────────────────────────────────────

with right:
    total = espaco_val + rec_val + pat_val + pocket_val + custos_val + trans_val + adicional

    breakdown = []
    if espaco_val:   breakdown.append(("Espaco",      espaco_sel,   espaco_val))
    if rec_val:      breakdown.append(("Recreacao",   rec_sel,      rec_val))
    if pat_val and pat_tipo == "Compartilhada":
        breakdown.append(("Patinacao", f"{n_patinadores} patinadores", pat_val))
    elif pat_val:
        breakdown.append(("Patinacao", "Exclusiva", pat_val))
    if pocket_val:   breakdown.append(("Pocket", f"{n_pocket} patinadores", pocket_val))
    for nome, val in custos_selecionados.items():
        breakdown.append(("Custo fixo", nome, val))
    if trans_val:    breakdown.append(("Transbordo",  trans_sel,    trans_val))
    if adicional:    breakdown.append(("Adicional",   "Manual",     adicional))

    breakdown_html = ""
    for categoria, desc, val in breakdown:
        breakdown_html += f"""
        <div class="breakdown-row">
            <span class="breakdown-label">{categoria} — {desc}</span>
            <span class="breakdown-value">{fmt(val)}</span>
        </div>"""

    if not breakdown_html:
        breakdown_html = '<p style="color:#4a6a9a;font-size:0.82rem;margin:0;">Nenhum servico selecionado ainda.</p>'

    st.markdown(f"""<div class="result-panel">
        <p class="result-label">Total estimado</p>
        <p class="result-total">{fmt(total)}</p>
        <div class="result-breakdown">
            {breakdown_html}
        </div>
    </div>""", unsafe_allow_html=True)

    # ── NOTES ───────────────────────────────
    st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)
    st.markdown("""<div class="glass-card">
        <p class="card-title"><span class="card-icon">📝</span> Observacoes</p>
    </div>""", unsafe_allow_html=True)

    st.text_area("Observacoes internas", placeholder="Notas sobre este orcamento...",
                 height=120, key="notes", label_visibility="collapsed")

    st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)

    # ── HORARIOS INFO ───────────────────────
    st.markdown("""<div class="glass-card">
        <p class="card-title"><span class="card-icon">🕐</span> Referencia de Horarios</p>
        <div style="font-size:0.78rem;color:#6a8ab0;line-height:1.8;">
            <p style="margin:0;"><span style="color:#a8c4f0;font-weight:600;">A+P Compartilhada</span> — Sab, Dom, Sex e Ter (16h, ate 15 na pista)</p>
            <p style="margin:0;"><span style="color:#a8c4f0;font-weight:600;">P Exclusiva</span> — Sab e Dom (1° ou ultimo horario) ou Sex</p>
            <p style="margin:0;"><span style="color:#a8c4f0;font-weight:600;">A+P Exclusivas</span> — Sab e Dom (1° ou ultimo horario) ou Sex</p>
            <p style="margin:4px 0 0;"><span style="color:#a8c4f0;font-weight:600;">Pocket</span> — Ate 15 pessoas patinando (50 na pista, 60 no total)</p>
        </div>
    </div>""", unsafe_allow_html=True)

