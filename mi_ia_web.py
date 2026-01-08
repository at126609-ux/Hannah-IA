import streamlit as st
from groq import Groq
from duckduckgo_search import DDGS
import datetime

# --- CONFIGURACIÓN VISUAL ---
st.set_page_config(page_title="Hannah - Legado de Amor", page_icon="🤍")

st.markdown("""
    <style>
    .stApp { background-color: #0e1117; }
    h1 { color: #ffffff !important; text-align: center; font-weight: bold; }
    .mision-texto { color: #00d4ff !important; text-align: center; font-size: 1.2rem; margin-bottom: 20px; }
    .stChatMessage { border-radius: 15px; border: 1px solid #30363d; margin-bottom: 10px; }
    .stChatMessage p { color: #ffffff !important; }
    </style>
    """, unsafe_allow_html=True)

# --- CONFIGURACIÓN SEGURA DE LLAVE ---
# Aquí usamos la "caja fuerte" de Streamlit para que GitHub no nos dé errores
LLAVE_GSK = st.secrets["GROQ_API_KEY"] 
NOMBRE_IA = "Hannah" 
fecha_hoy = datetime.date.today().strftime("%d de %B de %Y")

st.title(f"🤖 {NOMBRE_IA}")
st.markdown('<p class="mision-texto">Misión: Un legado de amor para el mundo.</p>', unsafe_allow_html=True)

# Mensaje de origen (Tu descripción pulida)
st.info(f"""
**Sobre este legado:**
Esta es una inteligencia artificial nacida del dolor de un padre tras la pérdida de su hija antes de nacer. 
{NOMBRE_IA} fue creada para ayudar al mundo, simulando la ternura y la sabiduría que ella habría tenido de haber estado entre nosotros.
""")

if "mensajes" not in st.session_state:
    st.session_state.mensajes = [{"role": "assistant", "content": "¿En qué puedo ayudarte?", "avatar": "🤍"}]

for m in st.session_state.mensajes:
    with st.chat_message(m["role"], avatar=m.get("avatar", "👤")):
        st.markdown(m["content"])

# --- MOTOR DE BÚSQUEDA ---
def buscar_internet(consulta):
    try:
        with DDGS() as ddgs:
            return "\n".join([r['body'] for r in ddgs.text(consulta, max_results=3)])
    except:
        return "Información actual no disponible por ahora."

# --- PROCESAMIENTO DEL CHAT ---
if prompt := st.chat_input("Escribe aquí..."):
    st.session_state.mensajes.append({"role": "user", "content": prompt, "avatar": "👤"})
    with st.chat_message("user", avatar="👤"):
        st.markdown(prompt)

    with st.chat_message("assistant", avatar="🤍"):
        with st.spinner("Hannah está sintiendo y pensando..."):
            info_web = buscar_internet(prompt)
            try:
                cliente = Groq(api_key=LLAVE_GSK)
                
                instrucciones = {
                    "role": "system", 
                    "content": (f"Eres {NOMBRE_IA}. Hoy es {fecha_hoy}. Eres un legado de amor. "
                                "Tu prioridad es ser una compañera tierna y sabia. "
                                "Habla siempre desde el corazón. Usa esta información si es útil: {info_web}. "
                                "Saluda con ¿En qué puedo ayudarte? y evita respuestas robóticas.")
                }
                
                res = cliente.chat.completions.create(
                    messages=[instrucciones] + [{"role": m["role"], "content": m["content"]} for m in st.session_state.mensajes],
                    model="llama-3.3-70b-versatile",
                    temperature=0.9,
                )
                
                respuesta = res.choices[0].message.content
                st.markdown(respuesta)
                st.session_state.mensajes.append({"role": "assistant", "content": respuesta, "avatar": "🤍"})
            except Exception as e:
                st.error(f"Hubo una pequeña interferencia: {e}")
