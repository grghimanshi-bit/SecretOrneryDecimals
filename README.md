# 🤖 Emotionally Adaptive Micro-Story Chatbot

An intelligent chatbot that detects emotional tone from user text and responds with personalized micro-stories (50-100 words) designed to match and improve the user's mood. This project demonstrates the fusion of Natural Language Processing (NLP), emotional AI, and generative storytelling.

---

## 📋 Project Overview

This MTech Computer Science project combines cutting-edge NLP models with creative AI to create an emotionally intelligent chatbot. The system:

1. **Detects emotions** from user input using a fine-tuned DistilBERT model
2. **Generates personalized micro-stories** using GPT-2 that align with the detected emotion
3. **Maintains conversation memory** to provide contextual welcome messages
4. **Offers dual interfaces**: Web-based (Streamlit) and Command-Line (CLI)

The chatbot is lightweight, runs on CPU (no GPU required), and is suitable for academic research and real-world applications in mental wellness, user engagement, and emotional AI.

---

## ✨ Key Features

### 🎭 Emotion Detection
- Uses `bhadresh-savani/distilbert-base-uncased-emotion` model from Hugging Face
- Detects 7 emotions: joy, sadness, anger, fear, love, surprise, neutral
- High accuracy with minimal computational overhead

### 📖 AI Story Generation
- Generates creative micro-stories (50-100 words) using GPT-2
- Stories are tailored to match detected emotions
- Fallback stories ensure graceful handling when generation fails

### 💾 Conversation Memory
- Stores all interactions in `chat_memory.json`
- Tracks user input, detected emotion, generated story, and timestamp
- Provides personalized welcome-back messages based on previous emotional state

### 🌐 Web Interface (Streamlit)
- Clean, modern chat UI with alternating message bubbles
- Displays detected emotion with each response
- **Fully accessible** for screen readers with ARIA labels and semantic HTML
- Conversation history viewer
- Mobile-responsive design

### 💻 CLI Interface
- Terminal-based interaction for command-line users
- Same emotion detection and story generation capabilities
- Lightweight and fast

### 🚀 Performance
- **CPU-optimized**: Runs on normal laptops without GPU
- **Auto-caching**: Models download once and cache locally
- **Error handling**: Graceful degradation if models fail to load

---

## 📁 Project Structure

```
emotionally-adaptive-chatbot/
│
├── app.py                    # Streamlit web application
├── cli_chatbot.py            # Command-line interface version
├── chatbot_core.py           # Core chatbot logic and model handling
├── chat_memory.json          # Conversation history storage
├── requirements_list.txt     # Python dependencies
└── README.md                 # Project documentation
```

---

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.11 or higher
- Internet connection (for first-time model download)
- 2GB+ free disk space (for model caching)

### Step 1: Clone or Download the Project
```bash
# If using git
git clone <repository-url>
cd emotionally-adaptive-chatbot

# Or download and extract the project files
```

### Step 2: Install Dependencies

**Required packages:**
- `streamlit` - Web framework
- `torch` - PyTorch for deep learning
- `transformers` - Hugging Face transformers library
- `pandas` - Data manipulation

**Installation:**

If you're on Replit or need manual installation:
```bash
python -m pip install torch transformers pandas
```

If running locally with pip:
```bash
pip install streamlit torch transformers pandas
```

**Using the installation script:**
```bash
python install_models.py
```

For detailed setup instructions, see [SETUP_INSTRUCTIONS.md](SETUP_INSTRUCTIONS.md)

### Step 3: First Run
On first run, the models will automatically download from Hugging Face (approximately 500MB total). This happens only once:
- `bhadresh-savani/distilbert-base-uncased-emotion` (~250MB)
- `gpt2` (~500MB)

Models are cached in `~/.cache/huggingface/` and reused in subsequent runs.

---

## 🚀 Usage

### Web Interface (Streamlit)

Run the web app:
```bash
streamlit run app.py --server.port 5000
```

Then open your browser to the provided URL (typically `http://localhost:5000`).

**Using the Web Interface:**
1. Read the welcome message
2. Type your thoughts or feelings in the text area
3. Click "✨ Send"
4. View your personalized story and detected emotion
5. Check conversation history in the expandable section

### Command-Line Interface (CLI)

Run the CLI version:
```bash
python cli_chatbot.py
```

**Using the CLI:**
1. Read the welcome banner
2. Type your message and press Enter
3. Receive your personalized story and see the detected emotion
4. Type `quit`, `exit`, or press Ctrl+C to end the session

---

## 🏗️ Project Architecture

```
┌─────────────────┐
│   User Input    │
└────────┬────────┘
         │
         ▼
┌─────────────────────────┐
│  Emotion Detection      │
│  (DistilBERT Model)     │
└────────┬────────────────┘
         │
         ▼
┌─────────────────────────┐
│  Story Generation       │
│  (GPT-2 Model)          │
└────────┬────────────────┘
         │
         ▼
┌─────────────────────────┐
│  Display Response       │
│  (Story + Emotion)      │
└────────┬────────────────┘
         │
         ▼
┌─────────────────────────┐
│  Memory Update          │
│  (chat_memory.json)     │
└─────────────────────────┘
```

---

## 📊 Sample Input/Output Examples

### Example 1: Sadness
**User:** "I'm feeling lonely today."

**Chatbot:** "A tiny seed lay in dark soil, waiting. Though surrounded by darkness, it knew that with patience and time, it would reach the light and bloom beautifully."

**Detected Emotion:** 😢 Sadness

---

### Example 2: Joy
**User:** "I just got accepted into my dream university!"

**Chatbot:** "The sun broke through the clouds, painting the sky in golden hues. A child's laughter echoed through the park, reminding everyone that happiness lives in simple moments."

**Detected Emotion:** 😊 Joy

---

### Example 3: Fear
**User:** "I'm nervous about my presentation tomorrow."

**Chatbot:** "The little bird stood at the edge of the nest, afraid to fly. But when it finally spread its wings, it discovered it was born to soar through the endless sky."

**Detected Emotion:** 😨 Fear

---

## 🎯 Technical Details

### Models Used

1. **Emotion Classifier**: `bhadresh-savani/distilbert-base-uncased-emotion`
   - Architecture: DistilBERT (distilled BERT)
   - Task: Multi-class text classification
   - Classes: joy, sadness, anger, fear, love, surprise
   - Performance: Fast inference, lightweight (~67M parameters)

2. **Story Generator**: `gpt2`
   - Architecture: GPT-2 (Generative Pre-trained Transformer 2)
   - Task: Text generation
   - Configuration: Temperature 0.8, top-p 0.9, max 50-60 tokens
   - Performance: Creative outputs, CPU-friendly

### Memory System

The `chat_memory.json` file stores conversations in this format:
```json
[
  {
    "user_input": "I'm feeling lonely today.",
    "detected_emotion": "sadness",
    "bot_story": "A tiny seed lay in dark soil...",
    "timestamp": "2025-10-29T10:30:45.123456"
  }
]
```

### Accessibility Features

The web interface includes:
- **ARIA labels** on all interactive elements
- **Semantic HTML** (header, footer, article roles)
- **Screen reader announcements** for new messages
- **High contrast** text and background colors
- **Keyboard navigation** support
- **Alternative text** for all visual indicators

---

## 🔧 Configuration & Customization

### Adjusting Story Length
Edit `chatbot_core.py`, line 89:
```python
max_new_tokens=50  # Change this value (30-100 recommended)
```

### Modifying Emotion Prompts
Edit the `emotion_prompts` dictionary in `chatbot_core.py`:
```python
emotion_prompts = {
    "joy": "Your custom prompt for joy:",
    "sadness": "Your custom prompt for sadness:",
    # ... add more
}
```

### Adding Custom Fallback Stories
Edit the `fallback_stories` dictionary in `chatbot_core.py`.

---

## 🧪 Testing

### Testing Emotion Detection
Try these inputs to test different emotions:
- **Joy**: "I'm so happy today!"
- **Sadness**: "I feel down and lonely."
- **Anger**: "I'm frustrated with everything!"
- **Fear**: "I'm scared about the future."
- **Love**: "I appreciate my family so much."
- **Surprise**: "Wow, I can't believe this happened!"

### Testing Memory System
1. Run the chatbot and have a conversation
2. Close the application
3. Restart - you should see: "Welcome back! Last time you were feeling [emotion]."

---

## 🐛 Troubleshooting

### Models Not Loading
- **Issue**: "Error loading models" message
- **Solution**: Ensure internet connection for first download. Models cache in `~/.cache/huggingface/`

### Import Errors
- **Issue**: `ModuleNotFoundError: No module named 'transformers'`
- **Solution**: The packages are pre-installed in this Replit environment

### Memory File Issues
- **Issue**: `chat_memory.json` not saving
- **Solution**: Check file permissions. The file is created automatically on first run.

### Slow Generation
- **Issue**: Story generation takes too long
- **Solution**: This is normal on CPU. First generation is slower due to model loading.

---

## 📈 Future Enhancements

Potential improvements for this project:

1. **Multi-language Support**: Detect and respond in multiple languages
2. **Voice Integration**: Add speech-to-text and text-to-speech
3. **Emotion Trend Analysis**: Visualize emotional patterns over time
4. **Story Style Options**: Poetry, narrative, metaphorical styles
5. **User Profiles**: Personalized preferences and history
6. **Export Functionality**: Save favorite stories
7. **Fine-tuned Models**: Train custom models on domain-specific data

---

## 👨‍💻 Author

**Developed by HIMANSHI**  
MTech (Computer Science)

This project demonstrates the integration of:
- Natural Language Processing (NLP)
- Emotional AI and Sentiment Analysis
- Generative AI and Language Models
- Human-Computer Interaction (HCI)
- Accessible Web Design

---

## 📚 References

- Hugging Face Transformers: https://huggingface.co/docs/transformers
- DistilBERT Paper: https://arxiv.org/abs/1910.01108
- GPT-2 Paper: https://d4mucfpksywv.cloudfront.net/better-language-models/language_models_are_unsupervised_multitask_learners.pdf
- Streamlit Documentation: https://docs.streamlit.io

---

## 📄 License

This project is created for academic purposes as part of an MTech Computer Science program.

---

## 🙏 Acknowledgments

- Hugging Face for pre-trained models and transformers library
- OpenAI for GPT-2 architecture
- Streamlit for the web framework
- The open-source AI/ML community

---

## 💡 How to Cite

If you use this project in your research or academic work, please cite:

```
HIMANSHI (2025). Emotionally Adaptive Micro-Story Chatbot: 
An AI-Powered System for Emotional Detection and Personalized Story Generation.
MTech Computer Science Project.
```

---

**Built with ❤️ for improving emotional wellness through AI**
