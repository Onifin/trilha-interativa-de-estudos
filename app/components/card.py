import streamlit as st

# NÃO PENSE, NEM POR UM SEGUNDO, QUE EU FIZ ESSE HTML E ESSE CSS SEM AUXÍLIO DE LLMS.

def _ensure_card_styles() -> None:
    if "_streamlit_card_styles" in st.session_state:
        return
    st.session_state["_streamlit_card_styles"] = True
    st.markdown(  # pyright: ignore[reportUnusedCallResult]
        """
        <style>
        .st-card-container { max-width: 900px; }
        .st-card {
            background: linear-gradient(180deg, rgba(255,255,255,0.02), rgba(0,0,0,0.03));
            border: 1px solid rgba(255,255,255,0.03);
            border-radius: 12px;
            margin-bottom: 12px;
            transition: transform .12s ease, box-shadow .12s ease;
        }
        .st-card a { 
            text-decoration: none; 
            color: inherit; 
            display: block; 
            padding: 18px 20px; 
        }
        .st-card:hover { transform: translateY(-4px); box-shadow: 0 10px 20px rgba(0,0,0,0.12); }
        .st-card-row { display:flex; gap: 14px; align-items:center; }
        .st-card-icon { font-size: 28px; width:42px; text-align:center; }
        .st-card-body { flex:1; }
        .st-card-title { margin:0; font-size:18px; font-weight:600; }
        .st-card-sub { margin:4px 0 0 0; color: rgba(255,255,255,0.6); font-size:13px; }
        </style>
        """,
        unsafe_allow_html=True,
    )

def card(
    label: str,
    href: str,
    subtitle: str = None,
    icon: str = None,
    image_url: str = None,
):
    _ensure_card_styles()

    if image_url:
        icon_html = f'<img src="{image_url}" style="width:42px;height:42px;border-radius:8px;object-fit:cover;" />'
    else:
        icon_html = f'<div class="st-card-icon">{icon or "📄"}</div>'

    subtitle_html = f'<p class="st-card-sub">{subtitle}</p>' if subtitle else ""

    # Removi a indentação da string para evitar conflito com Markdown
    html_content = f"""
<div class="st-card-container">
<div class="st-card">
<a href="{href}" target="_self">
<div class="st-card-row">
{icon_html}
<div class="st-card-body">
<div class="st-card-title">{label}</div>
{subtitle_html}
</div>
</div>
</a>
</div>
</div>
"""
    
    st.markdown(html_content, unsafe_allow_html=True)  # pyright: ignore[reportUnusedCallResult]