# Multilingual Emotionally Adaptive Micro-Story Chatbot

## Overview
A production-ready, intelligent chatbot that detects emotional tone from user text in **English, Hindi, or Hinglish** and responds with personalized micro-stories (50-100 words) in the user's detected language. Built for an MTech Computer Science project with enterprise-grade architecture.

## Recent Changes
- **2025-11-02**: Multilingual feature implementation completed
  - ✅ Added support for English, Hindi, and Hinglish
  - ✅ Implemented automatic language detection
  - ✅ Added translation capabilities
  - ✅ Created modular architecture (config.py, language_handler.py, logger_config.py)
  - ✅ Integrated production-grade logging system
  - ✅ Updated UI to show language indicators
  - ✅ Added multilingual fallback stories
  - ✅ Configured dependencies: langdetect, deep-translator, indic-transliteration

- **2025-11-02**: Initial Replit setup completed
  - Configured Python 3.11 environment
  - Installed dependencies: streamlit, pandas, torch (CPU), transformers
  - Set up Streamlit workflow on port 5000
  - Fixed pyproject.toml to properly handle PyPI and PyTorch CPU indexes

## Project Architecture

### Core Components (Modular Design)
1. **app.py**: Multilingual Streamlit web interface with language indicators
2. **chatbot_core.py**: Core chatbot logic with multilingual emotion detection and story generation
3. **language_handler.py**: Language detection and translation module with caching
4. **config.py**: Centralized configuration management for all settings
5. **logger_config.py**: Production logging system with file rotation
6. **cli_chatbot.py**: Command-line interface version (legacy)
7. **chat_memory.json**: Conversation history storage with language tracking (auto-created)

### Technology Stack
- **Frontend**: Streamlit (web UI framework)
- **Emotion Detection**: DistilBERT model from Hugging Face (`bhadresh-savani/distilbert-base-uncased-emotion`)
- **Story Generation**: GPT-2 model
- **Data Processing**: Pandas
- **ML Framework**: PyTorch (CPU-optimized)

### Key Features
- **Multilingual Support**: English, Hindi (हिंदी), and Hinglish
- **Automatic Language Detection**: Intelligently identifies user's language
- **Language-Matched Responses**: Stories generated in user's language
- **7 Emotion Types**: joy, sadness, anger, fear, love, surprise, neutral
- **AI-Generated Stories**: Tailored to detected emotions and translated to user's language
- **Conversation Memory**: Tracks language, emotion, and timestamp
- **Production Architecture**: Modular, scalable, with comprehensive error handling
- **Caching**: Translation caching for improved performance
- **Logging**: Production-grade logging for monitoring
- **Fallback Mode**: Graceful degradation with multilingual pre-written stories
- **Accessible UI**: ARIA labels, semantic HTML, language indicators

## Running the Application

### Web Interface
The Streamlit app runs automatically on port 5000. Access it through the Replit webview.

### CLI Interface
```bash
python cli_chatbot.py
```

## Configuration

### Streamlit Settings
Configured in `.streamlit/config.toml`:
- Server runs on 0.0.0.0:5000
- Headless mode enabled for Replit environment

### Dependencies
Managed via `pyproject.toml` with uv package manager:
- PyTorch from pytorch-cpu index (CPU-optimized builds)
- Other packages from PyPI

## First Run Notes
On first run, the AI models (~500MB-1GB) will download automatically from Hugging Face. This may take 5-10 minutes depending on connection speed. Models are cached locally for future runs.

## Development Notes
- The app includes graceful fallback behavior if models fail to load
- All AI processing runs on CPU (no GPU required)
- Conversation history persists in `chat_memory.json`
- The chatbot is designed for academic research and emotional wellness applications

## Author
Developed by HIMANSHI, MTech (Computer Science)
