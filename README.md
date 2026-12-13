# 📚 DOCUMIND – AI-Powered PDF Assistant

DOCUMIND is an AI-powered PDF question-answering application built using **Python, Streamlit, and Google's Gemini API**.

It allows users to upload PDF documents and ask questions about their contents. Gemini processes the extracted text and generates relevant answers, making it easier to understand and interact with study materials and notes.

## ✨ Features

- 📄 Upload PDF documents.
- 📝 Extract text from PDFs using PyPDF.
- 🤖 Ask questions about uploaded documents.
- 💡 Get AI-generated answers powered by Google Gemini.
- 💬 Interactive chat interface using Streamlit.

## 🛠️ Tech Stack

- **Python** – Backend programming
- **Streamlit** – User interface
- **Google Gemini API** – AI-powered responses
- **PyPDF** – PDF text extraction
- **uv** – Python dependency management

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/MahathiSaini12/DOCUMIND.git
cd DOCUMIND
```

### 2. Install dependencies

Install [uv](https://docs.astral.sh/uv/) if you haven't already.

```bash
uv sync
```

### 3. Configure environment variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_api_key_here
GEMINI_MODEL=your_model_name
```

Replace the placeholder values with your Gemini API key and the model configured by the project.

Never commit your `.env` file or expose your API key publicly.

### 4. Run the application

```bash
uv run streamlit run app.py
```

The application will open in your browser.

## 🚀 Future Improvements

- Improve document handling.
- Enhance the user experience.
- Add support for additional document formats.

## 👩‍💻 Author

**Mahathi Saini**

[GitHub](https://github.com/MahathiSaini12)