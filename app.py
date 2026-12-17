
import streamlit as st
from uuid import uuid4

# Import existing Career Mentor Agent
from main import career_agent


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI Career Mentor",
    page_icon="🎯",
    layout="wide"
)


# ==========================================
# 2. CUSTOM HEADER
# ==========================================

st.title("🎯 AI Career Mentor")

st.caption(
    "Your personal AI-powered career guidance assistant."
)

st.divider()


# ==========================================
# 3. SIDEBAR
# ==========================================

with st.sidebar:

    st.title("🚀 Career Mentor")

    st.write("Build your technical career with AI.")

    st.divider()

    st.subheader("Career Options")

    career = st.selectbox(
        "Choose your career",
        [
            "AI Engineer",
            "Frontend Developer",
            "Python Developer"
        ]
    )

    st.divider()

    st.subheader("Features")

    st.write("📚 Career Roadmaps")
    st.write("🎤 Interview Preparation")
    st.write("💡 Technical Skills")
    st.write("🧠 Conversation Memory")

    st.divider()

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.thread_id = str(uuid4())
        st.rerun()


# ==========================================
# 4. SESSION STATE
# ==========================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "thread_id" not in st.session_state:
    st.session_state.thread_id = str(uuid4())


# ==========================================
# 5. DISPLAY CHAT HISTORY
# ==========================================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# ==========================================
# 6. CHAT INPUT
# ==========================================

user_input = st.chat_input(
    "Ask about career roadmaps or interviews..."
)


# ==========================================
# 7. CONNECT WITH CAREER AGENT
# ==========================================

if user_input:

    # Display user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)

    # Create agent configuration
    config = {
        "configurable": {
            "thread_id": st.session_state.thread_id
        }
    }

    # Get response from Career Mentor
    with st.chat_message("assistant"):

        with st.spinner("Career Mentor is thinking..."):

            try:

                response = career_agent.invoke(
                    {
                        "messages": [
                            {
                                "role": "user",
                                "content": user_input
                            }
                        ]
                    },
                    config=config
                )

                assistant_response = (
                    response["messages"][-1].text
                )

                st.markdown(assistant_response)

                # Save assistant response
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": assistant_response
                })

            except Exception as error:

                st.error(
                    f"Something went wrong: {error}"
                )
