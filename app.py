
import streamlit as st

st.set_page_config(
    page_title="Nova AI",
    page_icon="✨",
    layout="wide"
)

# طراحی اختصاصی
st.markdown("""
<style>
.stApp {
    background: #0b1020;
    color: white;
}

section[data-testid="stSidebar"] {
    background: #11182b;
}

h1, h2, h3, p, label {
    color: white !important;
}

.stChatMessage {
    background: #17213a;
    border-radius: 16px;
    border: 1px solid #283653;
}

.stChatInput {
    border-radius: 15px;
}

header {
    background: transparent !important;
}
</style>
""", unsafe_allow_html=True)

# منوی کناری
with st.sidebar:
    st.title("✨ NOVA AI")
    st.caption("Your personal AI assistant")
    st.divider()

    st.subheader("گفتگو")
    if st.button("＋ گفتگوی جدید", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.divider()
    st.caption("Nova AI v1.0")
    st.caption("ساخته شده با ❤️")

# عنوان اصلی
st.title("✨ سلام! من Nova هستم")
st.markdown("### دستیار هوشمند شخصی تو")
st.write("هر سؤالی داری از من بپرس!")

# حافظه موقت گفتگو
if "messages" not in st.session_state:
    st.session_state.messages = []

# نمایش پیام‌ها
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# دریافت پیام کاربر
prompt = st.chat_input("پیامت رو برای Nova بنویس...")

if prompt:
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    answer = (
        "پیامت رو دریافت کردم! ✨ "
        "هنوز مغز هوش مصنوعی به Nova وصل نشده. "
        "در مرحله بعد این قابلیت رو اضافه می‌کنیم."
    )

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

    with st.chat_message("assistant"):
        st.markdown(answer)
