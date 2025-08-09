"# 🧠 MindHeal: AI Therapy Companion

MindHeal is an AI-powered therapeutic conversation platform built with Streamlit and Google's Gemini AI. It provides a safe space for users to share their thoughts and receive empathetic responses, emotional support, and practical wellness tips.

## 🌟 Features

- **Emotion Detection**: Advanced analysis of user messages to identify underlying emotions
- **Therapeutic Responses**: Human-like, empathetic responses based on CBT principles
- **Daily Wellness Tips**: Practical, actionable suggestions for mental well-being
- **Modern UI**: Clean, intuitive interface with a calming dark theme
- **Chat History**: Persistent conversation history during sessions
- **Privacy-Focused**: No data storage between sessions, ensuring user privacy

## 📋 Prerequisites

Before running MindHeal, ensure you have:

- Python 3.11 or higher
- Google API Key for Gemini AI
- Required Python packages (listed in requirements.txt)

## 🚀 Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd Karvyproject
```

2. Install required packages:
```bash
pip install -r requirements.txt
```

3. Set up your environment:
   - Create a `.env` file in the project root
   - Add your Google API key:
```
GOOGLE_API_KEY=your_api_key_here
```

## 💻 Usage

1. Start the application:
```bash
streamlit run AItherapist.py
```

2. Access the application in your web browser (typically at http://localhost:8501)

3. Start interacting:
   - Type your thoughts in the text area
   - Click "Send 🧠" to get a response
   - Use "Clear Chat 🗑️" to start a new session

## 🛠️ Key Components

- `AItherapist.py`: Main application file containing:
  - Gemini AI initialization and error handling
  - Chat interface and message processing
  - Session state management
  - UI styling and components

## 🎨 UI Features

- Dark theme with calming color scheme
- Chat-like message interface
- Styled message bubbles for user and AI responses
- Clear visual hierarchy
- Responsive layout
- Interactive buttons with hover effects

## 🔒 Privacy & Security

- No permanent storage of conversations
- API key securely managed through environment variables
- Session-only chat history
- No user data collection

## ⚠️ Important Notes

1. This is an AI assistant and not a replacement for professional mental health support
2. Always seek professional help for serious mental health concerns
3. Keep your API key confidential and never share it publicly

## 📦 Dependencies

Core dependencies include:
- `streamlit`: Web application framework
- `google-generativeai`: Gemini AI integration
- `python-dotenv`: Environment variable management
- Additional dependencies listed in `requirements.txt`

## 🤝 Contributing

Contributions are welcome! Please feel free to submit pull requests or create issues for:
- Bug fixes
- Feature enhancements
- Documentation improvements
- UI/UX suggestions

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👥 Support

For support:
- Create an issue in the repository
- Contact the maintainers
- Check the Streamlit and Gemini AI documentation

---

Built with ❤️ using Streamlit and Google's Gemini AI" 
