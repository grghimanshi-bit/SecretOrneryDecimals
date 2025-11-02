# Multilingual Emotionally Adaptive Micro-Story Chatbot

A production-ready, intelligent chatbot that detects emotional tone from user text in **English**, **Hindi**, or **Hinglish** and responds with personalized micro-stories (50-100 words) in the user's detected language. This project demonstrates the fusion of Natural Language Processing (NLP), emotional AI, language detection, translation, and generative storytelling.

## 🌟 Key Features

### 🌍 Multilingual Support
- **English**: Full support for English input and responses
- **Hindi (हिंदी)**: Native Hindi support with Devanagari script
- **Hinglish**: Support for romanized Hindi (Hindi written in English letters)
- **Automatic Language Detection**: Intelligently detects which language the user is typing in
- **Language-Matched Responses**: Responds in the same language as the user's input

### 🎭 Emotion Detection
- Uses `bhadresh-savani/distilbert-base-uncased-emotion` model from Hugging Face
- Detects 7 emotions: joy, sadness, anger, fear, love, surprise, neutral
- High accuracy with minimal computational overhead
- Multilingual keyword-based fallback detection

### 📖 AI Story Generation
- Generates creative micro-stories (50-100 words) using GPT-2
- Stories are tailored to match detected emotions
- Automatic translation to user's language
- Fallback stories in all three languages for graceful error handling

### 🏗️ Production-Ready Architecture
- **Modular Design**: Separated concerns with dedicated modules
  - `config.py` - Centralized configuration management
  - `language_handler.py` - Language detection and translation
  - `chatbot_core.py` - Core chatbot logic with emotion detection
  - `app.py` - Streamlit web interface
  - `logger_config.py` - Production logging system
- **Error Handling**: Comprehensive try-catch blocks and fallbacks
- **Logging**: Production-grade logging for monitoring and debugging
- **Performance**: Caching for translations, CPU-optimized models
- **Scalability**: Ready for horizontal scaling and deployment

### 💾 Conversation Memory
- Stores all interactions in `chat_memory.json`
- Tracks user input, detected emotion, detected language, generated story, and timestamp
- Provides personalized welcome-back messages based on previous language and emotional state

### 🌐 Web Interface (Streamlit)
- Clean, modern multilingual chat UI
- Language indicators for each message (🇬🇧 🇮🇳 🔤)
- Displays detected emotion with each response
- Fully accessible with ARIA labels and semantic HTML
- Conversation history viewer with language info
- Mobile-responsive design

### ⚡ Performance
- **CPU-optimized**: Runs on normal laptops without GPU
- **Auto-caching**: Models download once and cache locally
- **Translation caching**: LRU cache for improved translation performance
- **Error handling**: Graceful degradation if models fail to load

## 📁 Project Structure

```
multilingual-chatbot/
│
├── app.py                      # Streamlit web application
├── chatbot_core.py             # Core multilingual chatbot logic
├── language_handler.py         # Language detection and translation module
├── config.py                   # Centralized configuration
├── logger_config.py            # Production logging setup
├── chat_memory.json            # Conversation history storage (auto-created)
├── requirements_list.txt       # Python dependencies
├── pyproject.toml              # Project configuration and dependencies
├── .streamlit/config.toml      # Streamlit server configuration
└── README.md                   # This file
```

## 🚀 Installation & Setup

### Prerequisites
- Python 3.11 or higher
- Internet connection (for first-time model download)
- 2GB+ free disk space (for model caching)

### Step 1: Install Dependencies

The project uses `uv` for package management. Dependencies are already configured in `pyproject.toml`:

```bash
uv sync
```

Key dependencies:
- `streamlit` - Web framework
- `torch` - PyTorch for deep learning (CPU version)
- `transformers` - Hugging Face transformers library
- `pandas` - Data manipulation
- `langdetect` - Language detection
- `deep-translator` - Translation services
- `indic-transliteration` - Hinglish to Hindi conversion

### Step 2: First Run

On first run, the models will automatically download from Hugging Face (approximately 500MB-1GB total):
- `bhadresh-savani/distilbert-base-uncased-emotion` (~250MB)
- `gpt2` (~500MB)

Models are cached in `~/.cache/huggingface/` and reused in subsequent runs.

### Step 3: Run the Application

```bash
streamlit run app.py --server.port 5000
```

Then open your browser to the provided URL (typically `http://localhost:5000`).

## 💬 Usage

### Web Interface

1. **Start the app**: The interface loads with a welcome message
2. **Type your message**: In English, Hindi, or Hinglish
3. **Automatic Detection**: The system detects your language
4. **Get your story**: Receive a personalized micro-story in your language
5. **View history**: Check conversation history with language and emotion tags

### Example Inputs

**English:**
```
I'm feeling very happy today!
```

**Hindi:**
```
मैं आज बहुत खुश हूं!
```

**Hinglish:**
```
Main aaj bahut khush hoon!
```

All three will detect "joy" emotion and respond with an appropriate story in the respective language.

## 🎯 Technical Architecture

### Language Detection Flow

```
User Input → Language Detection → Translate to English (if needed)
    ↓
Emotion Detection → Story Generation in English
    ↓
Translate to User's Language → Display Response
```

### Models Used

1. **Emotion Classifier**: `bhadresh-savani/distilbert-base-uncased-emotion`
   - Architecture: DistilBERT (distilled BERT)
   - Task: Multi-class text classification
   - Performance: Fast inference, lightweight (~67M parameters)

2. **Story Generator**: `gpt2`
   - Architecture: GPT-2 (Generative Pre-trained Transformer 2)
   - Task: Text generation
   - Configuration: Temperature 0.8, top-p 0.9, max 50-60 tokens

3. **Language Detection**: `langdetect` with custom Hinglish patterns

4. **Translation**: `deep-translator` with Google Translate backend

### Memory System

The `chat_memory.json` file stores conversations:

```json
[
  {
    "user_input": "मैं आज बहुत खुश हूं!",
    "detected_emotion": "joy",
    "detected_language": "hi",
    "bot_story": "बादलों के बीच से सूरज निकला...",
    "timestamp": "2025-11-02T10:30:45.123456"
  }
]
```

## 🔧 Configuration

All configuration is centralized in `config.py`:

### Model Settings
- `EMOTION_MODEL`: Emotion detection model name
- `STORY_MODEL`: Story generation model name
- `MAX_STORY_LENGTH`: Maximum tokens for story generation
- `STORY_TEMPERATURE`: Creativity parameter

### Language Settings
- `SUPPORTED_LANGUAGES`: ["en", "hi", "hinglish"]
- `DEFAULT_LANGUAGE`: "en"
- `LANGUAGE_DETECTION_CONFIDENCE_THRESHOLD`: 0.7

### Logging
- `LOG_LEVEL`: "INFO" (configurable via environment variable)
- `LOG_FORMAT`: Timestamp, logger name, level, and message

## 🧪 Testing

### Test Language Detection

Try inputs in different languages:
- **English**: "I'm so happy today!"
- **Hindi**: "मैं बहुत दुखी हूं।"
- **Hinglish**: "Main bahut khush hoon!"

### Test Emotion Detection

Different emotions across languages:
- **Joy**: "I'm delighted!" / "मैं प्रसन्न हूं!" / "Main bahut khush hoon!"
- **Sadness**: "I feel lonely." / "मैं अकेला महसूस करता हूं।" / "Main akela mehsoos karta hoon."
- **Anger**: "I'm frustrated!" / "मैं निराश हूं!" / "Main pareshan hoon!"

## 🐛 Troubleshooting

### Models Not Loading
- **Issue**: "Error loading models" message
- **Solution**: Check internet connection. Models download automatically on first run.

### Translation Errors
- **Issue**: Responses not in correct language
- **Solution**: System will fallback to pre-written stories in the detected language

### Language Detection Issues
- **Issue**: Wrong language detected
- **Solution**: Type longer messages (>3 words) for better accuracy

## 📈 Production Deployment

### Environment Variables
```bash
LOG_LEVEL=INFO  # Set to DEBUG for detailed logs
```

### Deployment Configuration
Configured for Replit autoscale deployment:
```bash
streamlit run app.py --server.port 5000 --server.address 0.0.0.0
```

### Monitoring
- Logs are written to `chatbot.log` with rotation (max 10MB, 5 backups)
- Console output for real-time monitoring
- All errors logged with stack traces

## 🌟 Future Enhancements

1. **Additional Languages**: Add support for more Indian languages
2. **Voice Input/Output**: Speech-to-text and text-to-speech
3. **Emotion Trend Analysis**: Visualize emotional patterns over time
4. **Custom Story Styles**: Poetry, narrative, metaphorical styles
5. **User Profiles**: Personalized preferences and history
6. **API Endpoints**: RESTful API for integration with other apps

## 👨‍💻 Author

**Developed by HIMANSHI**  
MTech (Computer Science)

This project demonstrates:
- Natural Language Processing (NLP)
- Multilingual Computing
- Language Detection and Translation
- Emotional AI and Sentiment Analysis
- Generative AI and Language Models
- Production-Ready Software Architecture
- Human-Computer Interaction (HCI)
- Accessible Web Design

## 📚 References

- Hugging Face Transformers: https://huggingface.co/docs/transformers
- DistilBERT Paper: https://arxiv.org/abs/1910.01108
- GPT-2 Paper: https://d4mucfpksywv.cloudfront.net/better-language-models/language_models_are_unsupervised_multitask_learners.pdf
- Streamlit Documentation: https://docs.streamlit.io
- langdetect Library: https://github.com/Mimino666/langdetect
- deep-translator: https://github.com/nidhaloff/deep-translator

## 📄 License

This project is created for academic purposes as part of an MTech Computer Science program.

## 🙏 Acknowledgments

- Hugging Face for pre-trained models and transformers library
- OpenAI for GPT-2 architecture
- Streamlit for the web framework
- Google Translate for translation services
- The open-source AI/ML community

---

**Built with ❤️ for improving emotional wellness through AI across languages** 🌍
