# 🤖 AI Email Drafting Agent

An AI-powered Email Drafting Agent that generates professional emails using an LLM and automatically sends them using Gmail SMTP.

## 🚀 Features

- ✨ Generate professional emails using AI
- 📝 Automatic subject generation
- 📧 Send emails directly from the application
- 💻 Simple and user-friendly Streamlit interface
- ⚡ Fast AI response using Groq LLM

## 🛠️ Tech Stack

- Python
- Streamlit
- Groq API (Llama 3.3 70B)
- Gmail SMTP
- python-dotenv

## 📂 Project Structure

```
AI_Email_Agent/
│── app.py
│── llm_helper.py
│── email_sender.py
│── .env
│── requirements.txt
│── README.md
```

## ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/yourusername/AI_Email_Agent.git
```

Go to project directory

```bash
cd AI_Email_Agent
```

Install dependencies

```bash
pip install -r requirements.txt
```

## 🔑 Environment Variables

Create a `.env` file and add:

```env
GROQ_API_KEY=your_api_key
EMAIL=your_email@gmail.com
APP_PASSWORD=your_gmail_app_password
```

## ▶️ Run the Project

```bash
streamlit run app.py
```

## 📌 How It Works

1. Enter receiver email.
2. Describe the email you want.
3. AI generates a professional email.
4. Review the email.
5. Click **Send Email**.
6. Email is sent automatically.

## 📸 Demo

- AI-generated professional email
- Automatic email sending
- Streamlit-based interface

## 👩‍💻 Author

**Dhruti Movaliya**