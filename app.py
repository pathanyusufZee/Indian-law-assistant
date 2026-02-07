import streamlit as st
from law_engine import get_law_response, suggest_sections

# ---------- Session state ----------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "selected_query" not in st.session_state:
    st.session_state.selected_query = None

# ---------- Page config ----------
st.set_page_config(
    page_title="Indian Law Assistant",
    page_icon="⚖️",
    layout="centered"
)

st.sidebar.title("📚 Law Categories")
st.sidebar.info(
    "• IPC\n"
    "• CrPC\n"
    "• Constitution\n\n"
    "⚠️ Not legal advice"
)

st.title("⚖️ Indian Law Assistant")
st.caption("Ask about IPC, CrPC, Constitution — locally & free")
# ---------- Quick search (auto-suggest) ----------
def render_search(law_filter):
    typed = st.text_input(
        "🔍 Quick search (auto-suggest)",
        placeholder="Type section number or keyword...",
        key=f"search_{law_filter}"
    )

    if typed:
        suggestions = suggest_sections(typed, law_filter=law_filter)

        if suggestions:
            st.markdown("**Suggestions:**")
            for law_type, sec, title in suggestions:
                if st.button(
                    f"{law_type} {sec} – {title}",
                    key=f"{law_type}_{sec}_{law_filter}"
                ):
                    st.session_state.selected_query = f"{law_type} {sec}"
                    st.session_state.selected_law = law_filter

tab_ipc, tab_crpc, tab_const = st.tabs(["⚖️ IPC", "📜 CrPC", "📘 Constitution"])
with tab_ipc:
    render_search("IPC")

with tab_crpc:
    render_search("CrPC")

with tab_const:
    render_search("Constitution")



# ---------- Chat history ----------
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])


# ---------- Handle suggestion click ----------
if st.session_state.selected_query:
    query = st.session_state.selected_query
    law_filter = st.session_state.selected_law

    response = get_law_response(query, law_filter=law_filter)

    st.session_state.messages.append({
        "role": "user",
        "content": query
    })
    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

    st.session_state.selected_query = None
    st.session_state.selected_law = None

# ---------- Normal chat input ----------
user_input = st.chat_input("Ask your legal question...")

if user_input:
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)

    response = get_law_response(user_input)

    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

    with st.chat_message("assistant"):
        st.markdown(response)