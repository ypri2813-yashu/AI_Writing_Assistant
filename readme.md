# ✍️ AI Writing Assistant

An AI-powered writing assistant built using **Python, Streamlit, and Google Gemini API**. It helps users generate different types of written content with adjustable creativity.

## 🌟 Features

- **Blog Writing** – Generate blog content.
- **Email Drafting** – Create professional emails.
- **Code Explanation** – Understand code in simple language.
- **Social Media Posts** – Generate engaging social media content.
- **Temperature Control** – Adjust the creativity of generated responses.

## 🛠️ Technologies Used

- Python
- Streamlit
- Google Gemini API
- python-dotenv

## 📂 Project Structure

```text
AI-Writing-Assistant/
│
├── main.py
├── .env
├── .gitignore
└── requirements.txt
```

## ⚙️ Installation and Setup

**1. Clone the repository**

```bash
git clone YOUR_REPOSITORY_URL
cd AI-Writing-Assistant
```

**2. Install dependencies**

```bash
pip install -r requirements.txt
```

**3. Configure your API key**

Create a `.env` file in the project directory:

```env
GEMINI_API_KEY=your_api_key_here
```

**4. Run the application**

```bash
python -m streamlit run main.py
```

## 🔐 Environment Variables

The Gemini API key is stored in a `.env` file and accessed using `python-dotenv`.

Never upload your `.env` file or expose your API key on GitHub.

## 🚀 Future Improvements

- Add more writing templates.
- Allow users to download generated content.
- Improve prompt customization.
- Add writing tone selection.

## 👩‍💻 Author

Yashvanthika G

Developed as a beginner-friendly Generative AI project to explore API integration and AI-powered application development.