# Setup Instructions for Emotionally Adaptive Micro-Story Chatbot

## Important Note About Dependencies

This project requires the following Python packages:
- `torch` (PyTorch)
- `transformers` (Hugging Face Transformers)
- `pandas`
- `streamlit`

## Installation Methods

### Method 1: Manual Installation (Recommended for Replit)

If you're running this on Replit, you may need to manually install the PyTorch and Transformers packages:

```bash
# Open the Shell and run:
python -m pip install torch transformers pandas --no-cache-dir
```

### Method 2: Using the Installation Script

Run the provided installation script:

```bash
python install_models.py
```

This script will attempt to install all required packages automatically.

### Method 3: Package Manager

If using a local environment with standard pip:

```bash
pip install -r requirements_list.txt
```

## Verifying Installation

After installation, verify the packages are available:

```bash
python -c "import torch, transformers, pandas; print('✓ All packages installed!')"
```

## Running the Application

### Web Interface (Streamlit)
```bash
streamlit run app.py --server.port 5000
```

### CLI Interface
```bash
python cli_chatbot.py
```

## Troubleshooting

### If models don't load:
1. Check internet connection (models download on first run)
2. Verify packages are installed: `python -c "import torch, transformers"`
3. Check disk space (models require ~1GB)

### If installation fails:
- The app includes fallback behavior and will run with pre-written stories
- Try installing packages one at a time:
  ```bash
  python -m pip install torch
  python -m pip install transformers
  python -m pip install pandas
  ```

### Demo Mode:
If packages cannot be installed, the chatbot will operate in fallback mode with:
- Keyword-based emotion detection
- Pre-written micro-stories for each emotion
- Full conversation memory functionality

This allows you to demonstrate the concept even without the full AI models.

## First Run

On first run with models installed:
1. Models will download automatically (~500MB-1GB)
2. This may take 5-10 minutes depending on connection
3. Models are cached for future runs
4. Subsequent runs will be much faster

## System Requirements

- Python 3.11
- 2GB+ free disk space
- Internet connection (first run only)
- CPU (no GPU required)
