from streamlit.navigation.page import StreamlitPage
import streamlit as st
from streamlit_router import StreamlitRouter
from components.card import card
import base64

# --- Configuração da Imagem (Mantendo seu código original) ---
# image_path = "app/assets/images/moc.jpg"

# # Bloco try/except para garantir que o app não quebre se a imagem faltar
# try:
#     with open(image_path, "rb") as f:
#         data = f.read()
#         encoded = base64.b64encode(data)
#     data = "data:image/png;base64," + encoded.decode("utf-8")

# # --- Definição das Páginas com Títulos e Descrições Convidativas ---
# pages = [
#     {
#         "title": "1. Algoritmos", 
#         "desc": "Descubra a lógica e o passo a passo para resolver qualquer problema.", 
#         "route": "page1"
#     },
#     {
#         "title": "2. Expressões e Variáveis", 
#         "desc": "Aprenda a guardar informações e realizar cálculos essenciais.", 
#         "route": "page2"
#     },
#     {
#         "title": "3. Estruturas Condicionais", 
#         "desc": "Ensine seu programa a tomar decisões sozinho (If/Else).", 
#         "route": "page3"
#     },
#     {
#         "title": "4. Repetição Condicional (While)", 
#         "desc": "Crie ciclos inteligentes que rodam enquanto for necessário.", 
#         "route": "page4"
#     },
#     {
#         "title": "5. Laço Contado (For)", 
#         "desc": "Automatize tarefas repetitivas com controle total.", 
#         "route": "page5"
#     },
#     {
#         "title": "6. Vetores", 
#         "desc": "Domine o poder de armazenar múltiplos dados em uma estrutura.", 
#         "route": "page6"
#     },
# ]



# --- Funções das Páginas (Placeholders) ---

# def page1(router):
#     st.title("Algoritmos")
#     st.write("Bem-vindo ao mundo da lógica de programação.")
#     if st.button("Voltar ao Menu"): router.redirect(*router.build("index"))

# def page2(router):
#     st.title("Expressões e Variáveis")
#     st.write("Conteúdo sobre variáveis...")
#     if st.button("Voltar ao Menu"): router.redirect(*router.build("index"))

# def page3(router):
#     st.title("Estruturas Condicionais")
#     st.write("Conteúdo sobre If/Else...")
#     if st.button("Voltar ao Menu"): router.redirect(*router.build("index"))

# def page4(router):
#     st.title("Repetição (While)")
#     st.write("Conteúdo sobre While...")
#     if st.button("Voltar ao Menu"): router.redirect(*router.build("index"))

# def page5(router):
#     st.title("Laço Contado (For)")
#     st.write("Conteúdo sobre For...")
#     if st.button("Voltar ao Menu"): router.redirect(*router.build("index"))

# def page6(router):
#     st.title("Vetores")
#     st.write("Conteúdo sobre Arrays/Listas...")
#     if st.button("Voltar ao Menu"): router.redirect(*router.build("index"))

# # --- Configuração do Router ---
# router = StreamlitRouter()
# router.register(index, "/")

# # Registro dinâmico das páginas
# for page in pages:
#     router.register(globals()[page["route"]], f"/{page['route']}")

# router.serve()

algoritmos: StreamlitPage = st.Page(page="pages/algoritmos.py", title="Algoritmos", icon="📐") 

card(
    label="📘 Algoritmos",
    subtitle="Clique para ir para a página de algoritmos",
    href="algoritmos"
)