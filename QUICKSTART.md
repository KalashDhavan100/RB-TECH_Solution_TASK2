# Quick Start Guide

## 🚀 Get Started in 3 Minutes

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run the Application
```bash
python app.py
```

### Step 3: Open Browser
Navigate to: **http://127.0.0.1:5000**

---

## 📝 Example Text to Try

```
Artificial intelligence is transforming the world. 
Machine learning algorithms can process vast amounts of data. 
The future of technology looks incredibly promising.
```

---

## ⚡ Quick Commands

### Setup Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Mac/Linux
pip install -r requirements.txt
```

### Run Application
```bash
python app.py
```

### Test Individual Services
```bash
# Test text processing
python services/text_processing.py

# Test image fetcher
python services/image_fetcher.py

# Test TTS service
python services/tts_service.py
```

---

## 🎓 For Project Demonstration

1. **Start the server** before your presentation
2. **Prepare sample text** (2-3 sentences work best)
3. **First generation** takes ~1-2 minutes (show this live)
4. **Explain each step** while video is generating:
   - Text processing (NLP)
   - Image generation
   - Voice synthesis
   - Video compilation
5. **Play the final video** and discuss results

---

## 🐛 Quick Troubleshooting

| Problem | Solution |
|---------|----------|
| Module not found | `pip install -r requirements.txt` |
| Port 5000 in use | Change port in app.py |
| NLTK data missing | Run: `python -c "import nltk; nltk.download('punkt')"` |
| No internet | gTTS requires internet connection |

---

## 📊 What to Show in Demo

✅ **Live Demonstration**: Generate video from text  
✅ **Code Walkthrough**: Show modular structure  
✅ **Explain AI/NLP**: Tokenization, keywords  
✅ **Show Output**: Play generated video  
✅ **Discuss Future Scope**: Improvements possible  

---

**Need help?** Check the main [README.md](README.md) for detailed documentation.
