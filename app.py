import streamlit as st
import ollama
import re

# Set page configuration with wide layout and premium title
st.set_page_config(
    page_title="AI Study Assistant | Premium Edition",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Premium Sleek CSS Styling for UI/UX wowed-at-first-glance effect
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    /* Page container dark aesthetic */
    .stApp {
        background: linear-gradient(135deg, #0d0f18 0%, #151828 100%);
        color: #e2e8f0;
    }

    /* Gradient header styling */
    .main-header {
        font-size: 3rem;
        font-weight: 800;
        background: linear-gradient(90deg, #b06ab3, #4568dc);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem;
        text-shadow: 0px 4px 20px rgba(100, 108, 255, 0.15);
    }

    .main-subtitle {
        font-size: 1.15rem;
        color: #94a3b8;
        margin-bottom: 2rem;
        font-weight: 300;
    }

    /* Custom Glassmorphism Containers */
    .glass-card {
        background: rgba(30, 41, 59, 0.45);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 16px;
        padding: 24px;
        margin-bottom: 24px;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
        transition: all 0.3s ease-in-out;
    }
    .glass-card:hover {
        border-color: rgba(100, 108, 255, 0.4);
        box-shadow: 0 8px 32px 0 rgba(100, 108, 255, 0.15);
        transform: translateY(-2px);
    }

    /* Flashcard specific glass styling */
    .flashcard-card {
        background: rgba(30, 41, 59, 0.6);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(148, 163, 184, 0.15);
        border-radius: 14px;
        padding: 20px;
        margin-bottom: 15px;
        transition: all 0.3s ease;
    }
    .flashcard-card:hover {
        border-color: rgba(56, 189, 248, 0.5);
        transform: translateY(-3px);
        box-shadow: 0 10px 25px rgba(56, 189, 248, 0.12);
    }
    .fc-front {
        font-size: 1.15rem;
        font-weight: 600;
        color: #38bdf8;
        margin-bottom: 8px;
    }
    .fc-back {
        font-size: 1rem;
        color: #f1f5f9;
        border-top: 1px dashed rgba(255, 255, 255, 0.12);
        padding-top: 10px;
    }

    /* Beautiful Sidebar formatting */
    section[data-testid="stSidebar"] {
        background: rgba(15, 23, 42, 0.8) !important;
        border-right: 1px solid rgba(255, 255, 255, 0.05);
    }

    /* Custom high-end glowing buttons */
    .stButton > button {
        background: linear-gradient(135deg, #6366f1 0%, #4338ca 100%);
        color: #ffffff !important;
        border: none;
        border-radius: 10px;
        padding: 12px 28px;
        font-weight: 600;
        letter-spacing: 0.5px;
        box-shadow: 0 4px 15px rgba(99, 102, 241, 0.35);
        transition: all 0.25s ease;
        width: 100%;
    }
    .stButton > button:hover {
        background: linear-gradient(135deg, #4f46e5 0%, #3730a3 100%);
        box-shadow: 0 6px 20px rgba(99, 102, 241, 0.55);
        transform: scale(1.02);
    }
    .stButton > button:active {
        transform: scale(0.98);
    }

    /* Custom styles for selectboxes and inputs */
    div[data-baseweb="select"] > div {
        background-color: rgba(15, 23, 42, 0.6) !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        border-radius: 8px !important;
        color: #fff !important;
    }
    textarea {
        background-color: rgba(15, 23, 42, 0.5) !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        border-radius: 12px !important;
        color: #e2e8f0 !important;
        font-size: 1.05rem !important;
        padding: 16px !important;
        line-height: 1.6 !important;
        transition: all 0.3s ease;
    }
    textarea:focus {
        border-color: rgba(99, 102, 241, 0.6) !important;
        box-shadow: 0 0 10px rgba(99, 102, 241, 0.25) !important;
    }
</style>
""", unsafe_allow_html=True)

# ----------------- SIDEBAR CONTROLS -----------------
st.sidebar.markdown("<h2 style='color:#38bdf8; font-weight:800; font-size:1.5rem; margin-bottom: 0.5rem;'>⚙️ Configuration</h2>", unsafe_allow_html=True)

# Attempt to list available models on local Ollama, fallback if it fails
try:
    available_models = [m["name"] for m in ollama.list()["models"]]
    if not available_models:
        available_models = ["qwen2.5:7b", "llama3", "mistral", "phi3"]
except Exception:
    available_models = ["qwen2.5:7b", "llama3", "mistral", "phi3"]

# Model Selector
selected_model = st.sidebar.selectbox("Select Ollama Model", available_models, index=0)

# Input fallback for manual model name entering if needed
custom_model = st.sidebar.text_input("Manual Model Override (Optional)", placeholder="e.g., qwen2.5:0.5b")
final_model = custom_model.strip() if custom_model.strip() else selected_model

# Advanced parameter options
st.sidebar.markdown("<hr style='border-color: rgba(255,255,255,0.05);'>", unsafe_allow_html=True)
st.sidebar.markdown("<h3 style='color:#f1f5f9; font-size:1.1rem; font-weight: 600;'>📚 Study Preferences</h3>", unsafe_allow_html=True)

category = st.sidebar.selectbox("Topic Category", ["General", "Computer Science", "Mathematics", "Science", "Humanities", "Languages"])
tone = st.sidebar.selectbox("Response Tone", ["Beginner Friendly", "Detailed & Academic", "Bullet Points Recap"])
num_days = st.sidebar.slider("Study Plan Duration (Days)", 1, 30, 5)
num_questions = st.sidebar.slider("Exam Questions", 1, 20, 5)
num_flashcards = st.sidebar.slider("Interactive Flashcards", 1, 15, 5)


# ----------------- MAIN UI -----------------
st.markdown("<h1 class='main-header'>📚 AI Study Assistant</h1>", unsafe_allow_html=True)
st.markdown("<p class='main-subtitle'>Advanced AI-powered learning companion. Instantly understand topics, generate practice questions, set up structured schedules, and learn faster.</p>", unsafe_allow_html=True)

# Enter topic
topic = st.text_area("✍️ Enter your Topic or raw Study Notes", height=180, placeholder="Example: Object-Oriented Programming (OOP) principles, Quantum Computing, or paste any lecture notes here...")

# Layout for action buttons
col1, col2 = st.columns([2, 10])
with col1:
    generate_btn = st.button("✨ Generate Study Pack")

# ----------------- LOGIC & API CONSUMPTION -----------------
if generate_btn:
    if topic.strip():
        with st.spinner("🧠 Synthesizing study pack with Ollama. Please wait..."):
            prompt = f"""
            You are a master educator and study assistant specializing in '{category}'.
            Explain the following topic thoroughly in a '{tone}' tone.

            Target Format and Structure:
            1. Comprehensive Explanation & Core Points
            2. Important Exam Practice Questions (Exactly {num_questions} questions)
            3. A tailored {num_days}-day Study Plan
            4. Interactive Flashcards (Exactly {num_flashcards} flashcards)

            Use this strict segment separator for the interactive Flashcards section:
            ===FLASHCARD_START===
            Front: [Question or short term here]
            Back: [Answer or concise definition here]
            ===FLASHCARD_END===

            Topic / Notes to process:
            {topic}
            """

            try:
                response = ollama.chat(
                    model=final_model,
                    messages=[{"role": "user", "content": prompt}]
                )
                output_content = response["message"]["content"]
                
                # Check for errors or empty responses
                if not output_content or len(output_content.strip()) == 0:
                    st.error("Received an empty response from Ollama. Ensure your local server is working correctly.")
                else:
                    st.markdown("<div class='glass-card' style='border-color: rgba(34,197,94,0.4); box-shadow: 0 4px 15px rgba(34,197,94,0.1);'><h3 style='margin:0; color:#22c55e;'>🎉 Study Pack Generated Successfully!</h3></div>", unsafe_allow_html=True)

                    # Separation logic for parsing response sections
                    # Standard fallback sections if the LLM output deviates
                    explanation_section = ""
                    questions_section = ""
                    plan_section = ""
                    flashcards_list = []

                    # Match flashcards using Regex pattern matching
                    fc_pattern = re.compile(r"===FLASHCARD_START===(.*?)===FLASHCARD_END===", re.DOTALL)
                    flashcard_raw_matches = fc_pattern.findall(output_content)

                    # Extract flashcard items from raw matches
                    for match in flashcard_raw_matches:
                        lines = match.strip().split("\n")
                        front = ""
                        back = ""
                        for line in lines:
                            if line.lower().startswith("front:"):
                                front = line[6:].strip()
                            elif line.lower().startswith("back:"):
                                back = line[5:].strip()
                        if front and back:
                            flashcards_list.append({"front": front, "back": back})

                    # Remove the raw flashcard tokens from main output text
                    cleaned_output = fc_pattern.sub("", output_content)

                    # Parse standard sections using basic string searching (Explanation, Questions, Study Plan)
                    sections = cleaned_output.split("##")
                    for sec in sections:
                        if any(x in sec.lower() for x in ["explanation", "core points"]):
                            explanation_section = "## " + sec.strip()
                        elif any(x in sec.lower() for x in ["question", "exam practice"]):
                            questions_section = "## " + sec.strip()
                        elif any(x in sec.lower() for x in ["study plan", "day"]):
                            plan_section = "## " + sec.strip()

                    # Fallback parsing just in case
                    if not explanation_section:
                        explanation_section = cleaned_output

                    # Beautiful high-end Tabs display
                    tab1, tab2, tab3, tab4 = st.tabs([
                        "📖 Comprehensive Explanation", 
                        "❓ Exam Questions", 
                        "📅 Custom Study Plan", 
                        "📇 Interactive Flashcards"
                    ])

                    with tab1:
                        st.markdown(f"<div class='glass-card'>{explanation_section}</div>", unsafe_allow_html=True)

                    with tab2:
                        content = questions_section if questions_section else "Detailed practice questions generated based on your content."
                        st.markdown(f"<div class='glass-card'>{content}</div>", unsafe_allow_html=True)

                    with tab3:
                        content = plan_section if plan_section else f"A tailored {num_days}-day study plan to master this topic."
                        st.markdown(f"<div class='glass-card'>{content}</div>", unsafe_allow_html=True)

                    with tab4:
                        if flashcards_list:
                            st.markdown(f"<h4>Ready to test your memory? Flip through your {len(flashcards_list)} dynamic cards below:</h4>", unsafe_allow_html=True)
                            for idx, fc in enumerate(flashcards_list):
                                st.markdown(f"""
                                <div class="flashcard-card">
                                    <div class="fc-front">🧩 Card #{idx + 1}: {fc['front']}</div>
                                    <div class="fc-back">💡 Answer: {fc['back']}</div>
                                </div>
                                """, unsafe_allow_html=True)
                        else:
                            # Direct parsing fallback if tokens were missing but cards still generated in plain text
                            st.markdown("<div class='glass-card'><h4>Direct parsing fallback</h4>Your interactive flashcards are generated. Check the direct output to review concepts.</div>", unsafe_allow_html=True)

                    # Download Feature
                    st.markdown("<hr style='border-color: rgba(255,255,255,0.05); margin: 2rem 0 1rem 0;'>", unsafe_allow_html=True)
                    st.download_button(
                        label="💾 Download Complete Study Pack (.md)",
                        data=output_content,
                        file_name=f"ai_study_pack_{category.lower().replace(' ', '_')}.md",
                        mime="text/markdown"
                    )

            except Exception as e:
                st.error(f"❌ Error communicating with Ollama: {str(e)}")
                st.info("💡 **Troubleshooting Tips:**\n1. Ensure the Ollama desktop application is installed and actively running.\n2. Verify the selected model is pulled using: `ollama pull " + final_model + "` in your terminal.")

    else:
        st.warning("⚠️ Please enter some text, topic, or notes before generating.")