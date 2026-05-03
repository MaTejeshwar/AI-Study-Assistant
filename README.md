# 📚 Premium AI Study Assistant

An advanced, feature-rich **AI Study Assistant** built using **Python**, **Streamlit**, and **Ollama**.

Transform any topic or notes into comprehensive explanations, exam questions, tailored schedules, and visual interactive flashcards instantly! This premium edition includes a fully responsive glassmorphism dark-themed UI/UX, customized parameter controls, and automatic study pack downloads.

---

## 🌟 Premium Features

- **🎯 Advanced Study Controls:** Tailor response categories, adjust your generation tone, and set customized plan durations or question counts.
- **✨ Complete Learning Package:**
  - 📖 **Comprehensive Explanations** matching your chosen tone.
  - ❓ **Important Exam Practice Questions** with customizable quantities.
  - 📅 **Tailored Study Schedule** covering your chosen days.
  - 📇 **Dynamic Flashcards** parsing terms visually.
- **💎 Sleek UI/UX Design:** Dark mode aesthetics with glassmorphic containers, customized buttons, and micro-animations.
- **💾 Export to Markdown:** Download your complete generated study pack in one click.
- **🦙 Ollama Integration:** Automatic detection of local models and manual override support.

---

## 🛠️ Tech Stack

- **Framework:** [Streamlit](https://streamlit.io/)
- **Programming Language:** Python 3.11+
- **Inference Engine:** [Ollama](https://ollama.com/)
- **Default Core Models:** Qwen 2.5 (7B / 0.5B), Llama 3, Mistral, Phi-3

---

## 📂 Project Structure

```
AI_STUDY_ASSISTANT/
│
├── app.py              # Main premium Streamlit application
├── requirements.txt    # Application dependencies
├── README.md           # This comprehensive guide
└── .gitignore          # Version control ignore rules
```

---

## ▶️ Getting Started

### 1. Prerequisite: Install Ollama
Download and install the desktop client from the official website:
[https://ollama.com](https://ollama.com)

### 2. Install dependencies
Ensure Python is installed, then install project dependencies via pip:
```bash
pip install -r requirements.txt
```

### 3. Pull the default model
Make sure Ollama is running and pull your preferred model:
```bash
ollama pull qwen2.5:7b
```

### 4. Run the Premium Studio
```bash
streamlit run app.py
```

---

## 🌐 Deployment Evaluation & Guide

### Can this project be deployed on Vercel?
**No, not natively.**
Streamlit utilizes real-time WebSockets and relies on a long-running Python process. Vercel is designed for serverless architectures (Stateless functions with short execution timeouts) and does not natively support continuous Python frameworks like Streamlit.

### 🚀 Recommended Deployment Options

To deploy this Streamlit app online for free or low-cost, choose one of the following platforms:

#### Option 1: Streamlit Community Cloud (Highly Recommended)
1. Commit your project and push it to a public GitHub repository.
2. Sign up/log in at [share.streamlit.io](https://share.streamlit.io/).
3. Click **New app**, select your repository, specify `app.py` as your main path, and click **Deploy**.
4. *Note: Since this app uses local Ollama, to use it in production you will need to point the model client to a hosted endpoint (e.g. OpenAI or Groq) by adding a token configuration.*

#### Option 2: Render or Railway
1. Create a `Dockerfile` for your Streamlit application:
   ```dockerfile
   FROM python:3.11-slim
   WORKDIR /app
   COPY . .
   RUN pip install --no-cache-dir -r requirements.txt
   EXPOSE 8501
   CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
   ```
2. Connect your GitHub repository to [Render](https://render.com/) or [Railway](https://railway.app/).
3. Select **Web Service**, deploy with your Dockerfile, and expose port `8501`.

---

## 🎯 Project Objective

This project is created as a certificate submission based on **Project 2: AI Study Assistant**.

The main objective is to help students understand concepts easily with the help of AI.

---

## 👨‍💻 Author

**M. A. Tejeshwar**  
B.E CSE-AIML Student