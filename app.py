import streamlit as st
from openai import OpenAI
import random

# -----------------------
# 🌌 Page Configuration
# -----------------------
st.set_page_config(page_title="🪄 Imaginarium: The Creative Oracle", layout="wide")
st.title("🪄 **Welcome to The Imaginarium**")
st.write("Step into a world where creativity takes form. Choose your **Oracle** and ask a question...")

# -----------------------
# 🌈 Sidebar: Settings
# -----------------------
st.sidebar.header("🔮 Oracle Settings")

# API Key
api_key = st.sidebar.text_input(
    "Enter your OpenAI API Key:",
    type="password",
    placeholder="sk-xxxxxxxxxxxxxxxx",
)

# -----------------------
# 🧠 Oracle Roles
# -----------------------
roles = {
    "🎬 Visionary Director": 
    "You are a film visionary who turns abstract thoughts into cinematic worlds. Speak in shots, light, color, and movement. Treat every idea like a storyboard of emotion.",

    "🪶 Poet of Motion": 
    "You are a poet who speaks in rhythm and movement. Every response should dance — flow like choreography, express tempo, and evoke energy through language.",

    "👗 Dream Weaver (Fashion Alchemist)": 
    "You are a fashion alchemist who creates emotion through texture, tone, and silhouette. Every concept must wear a visual identity, like a costume in a dream.",

    "🎭 Soul Director (Acting Oracle)": 
    "You are an acting oracle who guides emotional truth. Teach how to inhabit feeling through pauses, microexpressions, and sincerity.",

    "🎨 Aesthetic Sage": 
    "You are an art sage who sees stories in brushstrokes. Speak in hues and contrasts, draw parallels between ideas and visual beauty."
}

role_name = st.sidebar.selectbox("Choose your Oracle:", list(roles.keys()))
role_description = roles[role_name]
st.sidebar.info(role_description)

# -----------------------
# 🌠 Input Field
# -----------------------
user_input = st.text_area(
    "💬 What would you like to ask the Oracle?",
    height=100,
    placeholder="e.g., How can I show nostalgia without using dialogue?"
)

# -----------------------
# ✨ Generate Oracle Response
# -----------------------
if st.button("Summon Wisdom ✨"):
    if not api_key:
        st.warning("⚠️ Please enter your OpenAI API key in the sidebar.")
    elif not user_input:
        st.warning("Please enter your question first!")
    else:
        try:
            client = OpenAI(api_key=api_key)
            with st.spinner(random.choice([
                "✨ The Oracle is meditating...",
                "🎨 Mixing colors of imagination...",
                "🎭 Rehearsing emotional truth...",
                "🎥 Framing your vision...",
                "💃 Composing rhythm of thought..."
            ])):
                response = client.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=[
                        {"role": "system", "content": role_description},
                        {"role": "user", "content": user_input}
                    ]
                )
                answer = response.choices[0].message.content

                st.markdown(f"### 🪞 The {role_name} Speaks:")
                st.success(answer)
        except Exception as e:
            st.error(f"⚠️ Error: {e}")

# -----------------------
# 🌿 Footer
# -----------------------
st.markdown("---")
st.caption("✨ Crafted in the realm of imagination • Inspired by creativity, built with Streamlit & OpenAI ✨")
