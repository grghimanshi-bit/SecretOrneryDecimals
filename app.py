import streamlit as st
from chatbot_core import EmotionalChatbot
from datetime import datetime

st.set_page_config(
    page_title="Emotionally Adaptive Micro-Story Chatbot",
    page_icon="🤖",
    layout="centered",
    initial_sidebar_state="collapsed"
)

EMOTION_COLORS = {
    "joy": "#FFD700",
    "sadness": "#4682B4",
    "anger": "#FF6347",
    "fear": "#9370DB",
    "love": "#FF69B4",
    "surprise": "#FF8C00",
    "neutral": "#808080"
}

EMOTION_EMOJIS = {
    "joy": "😊",
    "sadness": "😢",
    "anger": "😠",
    "fear": "😨",
    "love": "❤️",
    "surprise": "😲",
    "neutral": "😐"
}


def initialize_session_state():
    if 'chatbot' not in st.session_state:
        st.session_state.chatbot = EmotionalChatbot()
    
    if 'messages' not in st.session_state:
        st.session_state.messages = []
        welcome_msg = st.session_state.chatbot.get_welcome_message()
        st.session_state.messages.append({
            "role": "assistant",
            "content": welcome_msg,
            "emotion": None
        })
    
    if 'chat_started' not in st.session_state:
        st.session_state.chat_started = False


def display_message(role, content, emotion=None):
    if role == "user":
        with st.container():
            st.markdown(
                f"""
                <div role="article" aria-label="User message" style="
                    background-color: #E3F2FD;
                    padding: 15px;
                    border-radius: 10px;
                    margin: 10px 0;
                    border-left: 4px solid #2196F3;
                ">
                    <strong style="color: #1976D2;">💭 You:</strong><br/>
                    <span style="color: #333; font-size: 16px;">{content}</span>
                </div>
                """,
                unsafe_allow_html=True
            )
    else:
        emotion_color = EMOTION_COLORS.get(emotion.lower() if emotion else "neutral", "#808080")
        emotion_emoji = EMOTION_EMOJIS.get(emotion.lower() if emotion else "neutral", "🤖")
        
        with st.container():
            st.markdown(
                f"""
                <div role="article" aria-label="Chatbot response" style="
                    background-color: #F5F5F5;
                    padding: 15px;
                    border-radius: 10px;
                    margin: 10px 0;
                    border-left: 4px solid {emotion_color};
                ">
                    <strong style="color: #555;">🤖 Chatbot:</strong><br/>
                    <p style="color: #333; font-size: 16px; line-height: 1.6;">{content}</p>
                    {f'<span role="status" aria-label="Detected emotion" style="color: {emotion_color}; font-weight: bold;">🎭 Detected emotion: {emotion_emoji} {emotion.capitalize()}</span>' if emotion else ''}
                </div>
                """,
                unsafe_allow_html=True
            )


def main():
    initialize_session_state()
    
    st.markdown(
        """
        <header role="banner">
            <h1 style="text-align: center; color: #1976D2;">
                🤖 Emotionally Adaptive Micro-Story Chatbot
            </h1>
            <p style="text-align: center; color: #666; font-size: 18px;" role="doc-subtitle">
                Share your thoughts and feelings, and I'll respond with a personalized micro-story that matches your emotional state.
            </p>
        </header>
        <hr style="margin: 20px 0;">
        """,
        unsafe_allow_html=True
    )
    
    st.markdown(
        """
        <div role="note" aria-label="Information" style="
            background-color: #FFF3E0;
            padding: 12px;
            border-radius: 8px;
            border-left: 4px solid #FF9800;
            margin-bottom: 20px;
        ">
            <strong>ℹ️ How it works:</strong> Tell me how you're feeling or share what's on your mind. 
            I'll detect your emotion and create a short, comforting story just for you.
        </div>
        """,
        unsafe_allow_html=True
    )
    
    chat_container = st.container()
    
    with chat_container:
        st.markdown('<div role="log" aria-label="Chat messages" aria-live="polite">', unsafe_allow_html=True)
        for message in st.session_state.messages:
            display_message(
                message["role"],
                message["content"],
                message.get("emotion")
            )
        st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    with st.form(key="chat_form", clear_on_submit=True):
        st.markdown(
            '<label for="user_input" style="font-weight: bold; color: #333;">Your message:</label>',
            unsafe_allow_html=True
        )
        user_input = st.text_area(
            "Your message",
            placeholder="Type your message here... (e.g., 'I'm feeling lonely today')",
            height=100,
            max_chars=500,
            key="user_input",
            label_visibility="collapsed",
            help="Share your thoughts or feelings"
        )
        
        col1, col2, col3 = st.columns([1, 1, 1])
        with col2:
            submit_button = st.form_submit_button(
                "✨ Send",
                use_container_width=True,
                type="primary"
            )
    
    if submit_button and user_input.strip():
        with st.spinner("🤔 Understanding your emotions and crafting a story..."):
            st.session_state.messages.append({
                "role": "user",
                "content": user_input,
                "emotion": None
            })
            
            story, emotion = st.session_state.chatbot.chat(user_input)
            
            st.session_state.messages.append({
                "role": "assistant",
                "content": story,
                "emotion": emotion
            })
            
            st.session_state.chat_started = True
        
        st.rerun()
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    with st.expander("📊 View Conversation History"):
        memory = st.session_state.chatbot.load_memory()
        if memory:
            st.markdown(f"**Total conversations:** {len(memory)}")
            for idx, interaction in enumerate(reversed(memory[-10:]), 1):
                emotion = interaction["detected_emotion"]
                emotion_emoji = EMOTION_EMOJIS.get(emotion.lower(), "🤖")
                timestamp = datetime.fromisoformat(interaction["timestamp"]).strftime("%Y-%m-%d %H:%M")
                
                st.markdown(f"**{idx}. {timestamp}** {emotion_emoji} *{emotion}*")
                st.markdown(f"> User: {interaction['user_input'][:100]}...")
                st.markdown("---")
        else:
            st.info("No conversation history yet. Start chatting to build your history!")
    
    st.markdown(
        """
        <footer role="contentinfo" style="
            text-align: center;
            padding: 20px;
            margin-top: 40px;
            border-top: 1px solid #ddd;
            color: #666;
            font-size: 14px;
        ">
            <p>💡 <strong>Accessibility:</strong> This chatbot is designed with screen reader compatibility using proper ARIA labels and semantic HTML.</p>
            <p>Developed by <strong>HIMANSHI</strong>, MTech (Computer Science)</p>
            <p style="font-size: 12px; color: #999;">Using Hugging Face Transformers • Emotion Detection • AI Story Generation</p>
        </footer>
        """,
        unsafe_allow_html=True
    )


if __name__ == "__main__":
    main()
