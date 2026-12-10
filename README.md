# 🤖 Packiya AI – Study Assistant

An AI-powered Study Assistant built using **Python, Gradio, and Google Gemini API**. It helps students understand concepts through two different explanation styles: Friendly and Academic.

## ✨ Features

- 🤝 **Friendly Mode:** Explains concepts like a friend, using simple conversations and real-world examples.
- 🎓 **Academic Mode:** Explains concepts like a personal teacher or mentor, using a structured academic format and applications.
- 💬 **Interactive Chat Interface:** Ask questions and receive AI-generated explanations.
- ⚡ **Powered by Gemini:** Uses Google's Gemini model to generate responses.
- 🌐 **Web-based Interface:** Simple and user-friendly interface built with Gradio.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Gradio | User interface |
| Google Gemini API | LLM integration |
| python-dotenv | Environment variable management |

## 📁 Project Structure

```text
Packiya-AI/
│
├── app.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Packiya-AI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Mac/Linux:**
```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Gemini API Key

Get your API key from [Google AI Studio](https://aistudio.google.com/).

Create a `.env` file in the project directory:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Never share your API key publicly or upload your `.env` file to GitHub.

### 5. Run the application

```bash
python app.py
```

Open the local Gradio URL displayed in your terminal.

## 🚀 Deployment

This application can be deployed using Python-compatible hosting platforms such as:

- [Render](https://render.com/)
- [Google Cloud Run](https://cloud.google.com/run)
- [Hugging Face Spaces](https://huggingface.co/spaces)

For deployment, configure `GEMINI_API_KEY` as an environment variable on your hosting platform.

**Note:** Configure Gradio to listen on `0.0.0.0` and the hosting platform's assigned port when deploying.

## 🎯 Project Objective

The main objective of Packiya AI is to make learning easier and more accessible for students by providing personalized explanations based on their preferred learning style.

## 🔮 Future Improvements

- Add Tamil + English explanation modes.
- Add conversation history.
- Support PDF-based question answering.
- Add voice-based interaction.
- Integrate Retrieval-Augmented Generation (RAG).
- Improve the user interface.

## 👨‍💻 Developer

**Packiyaraj V**

- GitHub: [PackiyaRaj025](https://github.com/PackiyaRaj025)
- LinkedIn: [Connect with me](https://www.linkedin.com/in/packiyaraj-v-5a220530a/)

---

⭐ If you find this project useful, consider giving it a star!

**Built with ❤️ using Python, Gradio and Gemini AI.**
