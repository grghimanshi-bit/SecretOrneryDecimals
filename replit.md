# Emotionally Adaptive Micro-Story Chatbot

## Overview
An intelligent chatbot that detects emotional tone from user text and responds with personalized micro-stories (50-100 words) designed to match and improve the user's mood. Built for an MTech Computer Science project.

## Recent Changes
- **2025-11-02**: Initial Replit setup completed
  - Configured Python 3.11 environment
  - Installed dependencies: streamlit, pandas, torch (CPU), transformers
  - Set up Streamlit workflow on port 5000
  - Fixed pyproject.toml to properly handle PyPI and PyTorch CPU indexes

## Project Architecture

### Core Components
1. **app.py**: Streamlit web interface with accessible design (ARIA labels, semantic HTML)
2. **chatbot_core.py**: Core chatbot logic with emotion detection and story generation
3. **cli_chatbot.py**: Command-line interface version
4. **chat_memory.json**: Conversation history storage (auto-created)

### Technology Stack
- **Frontend**: Streamlit (web UI framework)
- **Emotion Detection**: DistilBERT model from Hugging Face (`bhadresh-savani/distilbert-base-uncased-emotion`)
- **Story Generation**: GPT-2 model
- **Data Processing**: Pandas
- **ML Framework**: PyTorch (CPU-optimized)

### Key Features
- 7 emotion types: joy, sadness, anger, fear, love, surprise, neutral
- AI-generated micro-stories tailored to detected emotions
- Conversation memory with welcome-back messages
- Fallback mode with keyword-based emotion detection and pre-written stories
- Fully accessible web interface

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
