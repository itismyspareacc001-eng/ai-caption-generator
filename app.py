import streamlit as st
import google.generativeai as genai

# ==========================================
# PAGE
# ==========================================

st.set_page_config(
    page_title="AI Caption Generator",
    page_icon="📱"
)

# ==========================================
# GEMINI
# ==========================================

genai.configure(
    api_key=st.secrets["GEMINI_API_KEY"]
)

model = genai.GenerativeModel(
    "gemini-2.5-flash"
)

# ==========================================
# SESSION STATE
# ==========================================

if "caption" not in st.session_state:
    st.session_state.caption = ""

if "review" not in st.session_state:
    st.session_state.review = ""

# ==========================================
# UI
# ==========================================

st.title("📱 AI Caption Generator")

platform = st.selectbox(
    "Platform",
    [
        "Instagram",
        "LinkedIn",
        "Facebook",
        "X",
        "YouTube"
    ]
)

style = st.selectbox(
    "Style",
    [
        "Professional",
        "Marketing",
        "Educational",
        "Inspirational",
        "Funny"
    ]
)

topic = st.text_area(
    "Topic"
)

# ==========================================
# BUTTONS
# ==========================================

col1,col2 = st.columns(2)

with col1:

    generate = st.button(
        "Generate Caption"
    )

with col2:

    review = st.button(
        "Review Caption"
    )

# ==========================================
# GENERATE
# ==========================================

if generate:

    prompt = f"""
You are a social media expert.

Platform:
{platform}

Style:
{style}

Topic:
{topic}

Create:

1. Caption
2. Emojis
3. CTA
4. 5 Hashtags

Return only final caption.
"""

    response = model.generate_content(
        prompt
    )

    st.session_state.caption = (
        response.text
    )

# ==========================================
# REVIEW
# ==========================================

if review:

    prompt = f"""
Review this social media caption.

Provide:

1. Engagement Score
2. Strengths
3. Weaknesses
4. Suggestions

Caption:

{st.session_state.caption}
"""

    response = model.generate_content(
        prompt
    )

    st.session_state.review = (
        response.text
    )

# ==========================================
# OUTPUT
# ==========================================

if st.session_state.caption:

    st.subheader(
        "Generated Caption"
    )

    st.markdown(
        st.session_state.caption
    )

    st.download_button(
        "📥 Download Caption",
        data=st.session_state.caption,
        file_name="caption.txt"
    )

if st.session_state.review:

    with st.expander(
        "📊 Caption Review"
    ):

        st.markdown(
            st.session_state.review
        )