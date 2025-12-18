# 🎬 AI Text-to-Video Converter

> **A Demo Prototype for College Projects**  
> Automatically converts text paragraphs into engaging videos with AI-powered narration and visuals.

---

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Technology Stack](#technology-stack)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [How to Run](#how-to-run)
- [Usage](#usage)
- [How It Works](#how-it-works)
- [API Configuration (Optional)](#api-configuration-optional)
- [Academic Considerations](#academic-considerations)
- [Future Enhancements](#future-enhancements)
- [Troubleshooting](#troubleshooting)
- [License](#license)

---

## 🎯 Overview

This is a **basic-level AI Text-to-Video Converter** suitable for college demonstrations, mini-projects, or capstone projects. The application accepts text input from users and automatically converts it into a short video with:

- **Visual scenes** generated from keywords
- **Voice narration** for each sentence
- **Professional transitions** (fade-in/fade-out)
- **MP4 video output** ready to download

**Note:** This is a demo prototype designed for educational purposes, not a production-ready system.

---

## ✨ Features

### Core Features
- ✅ **Text Input via Web Form** - Simple Flask-based HTML interface
- ✅ **NLP Text Processing** - Sentence splitting and keyword extraction using NLTK
- ✅ **Scene Generation** - Each sentence becomes a 4-5 second scene
- ✅ **Automatic Image Fetching** - Placeholder images with keyword overlays
- ✅ **Text-to-Speech** - Natural voice narration using Google TTS (gTTS)
- ✅ **Video Creation** - Professional videos with MoviePy
- ✅ **Smooth Transitions** - Fade-in and fade-out effects
- ✅ **Video Download** - Direct MP4 download from browser

### AI/ML Concepts Demonstrated
- **Natural Language Processing (NLP)** - Tokenization, stopword removal, keyword extraction
- **Automation** - End-to-end pipeline from text to video
- **Multimedia Processing** - Image, audio, and video manipulation
- **API Integration** - Optional image fetching from Pexels

---

## 🛠️ Technology Stack

| Component | Technology |
|-----------|-----------|
| **Language** | Python 3.8+ |
| **Web Framework** | Flask |
| **NLP** | NLTK (Natural Language Toolkit) |
| **Text-to-Speech** | gTTS (Google Text-to-Speech) |
| **Image Processing** | Pillow (PIL) |
| **Video Processing** | MoviePy |
| **Image Fetching** | Requests + Pexels API (optional) |
| **Frontend** | HTML5, CSS3, JavaScript |

---

## 📁 Project Structure

```
text_to_video_ai/
│
├── app.py                      # Main Flask application
├── requirements.txt            # Python dependencies
│
├── templates/
│   └── index.html             # Web interface
│
├── static/
│   ├── images/                # Generated scene images
│   ├── audio/                 # Generated audio narrations
│   └── video/                 # Final output videos
│
├── services/
│   ├── __init__.py
│   ├── text_processing.py     # NLP logic
│   ├── image_fetcher.py       # Image generation/fetching
│   ├── tts_service.py         # Text-to-speech conversion
│   └── video_generator.py     # Video creation with MoviePy
│
└── README.md                   # Project documentation
```

---

## 📦 Prerequisites

### System Requirements
- **Python 3.8+** installed
- **pip** (Python package manager)
- **Internet connection** (for downloading NLTK data and optional image fetching)

### Windows Users
- FFmpeg will be automatically installed via `imageio-ffmpeg` package

### Optional
- **Pexels API Key** (for real stock images instead of placeholders)
  - Get free API key: https://www.pexels.com/api/

---

## 🚀 Installation

### Step 1: Clone or Download the Project

```bash
cd c:\BitRoot\text_to_video_ai
```

### Step 2: Create Virtual Environment (Recommended)

```bash
python -m venv venv
```

### Step 3: Activate Virtual Environment

**Windows:**
```bash
venv\Scripts\activate
```

**Mac/Linux:**
```bash
source venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

This will install all required packages:
- Flask (web framework)
- NLTK (NLP)
- gTTS (text-to-speech)
- MoviePy (video editing)
- Pillow (image processing)
- And more...

### Step 5: Download NLTK Data

The application will automatically download required NLTK data on first run. Alternatively, you can manually download:

```python
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords')"
```

---

## ▶️ How to Run

### Start the Application

```bash
python app.py
```

You should see:
```
==============================================================
🎯 AI TEXT-TO-VIDEO CONVERTER
==============================================================
Starting Flask server...
Open your browser and navigate to: http://127.0.0.1:5000
==============================================================
```

### Access the Web Interface

1. Open your web browser
2. Navigate to: **http://127.0.0.1:5000**
3. Enter your text in the form
4. Click **"Generate Video"**
5. Wait for processing (1-2 minutes)
6. Watch and download your video!

---

## 📖 Usage

### Example Input Text

```
Artificial intelligence is transforming the world. 
Machine learning algorithms can process vast amounts of data. 
The future of technology looks incredibly promising.
```

### Processing Steps

1. **Text Analysis**: Splits text into 3 sentences
2. **Keyword Extraction**: Identifies key terms from each sentence
3. **Image Generation**: Creates visual scenes based on keywords
4. **Voice Narration**: Converts each sentence to speech
5. **Video Compilation**: Combines images and audio with transitions
6. **Output**: Generates `video_[timestamp].mp4`

### Tips for Best Results

- ✅ Use **3-5 sentences** for optimal video length
- ✅ Write **clear, descriptive sentences**
- ✅ Each sentence should represent **one complete idea**
- ✅ Use **simple language** for better keyword extraction
- ❌ Avoid very long paragraphs (splits into many scenes)
- ❌ Avoid single-word inputs

---

## 🔧 How It Works

### Architecture Overview

```
User Input (Text)
      ↓
[Text Processing Service]
  • Sentence tokenization (NLTK)
  • Keyword extraction
      ↓
[Image Fetcher Service]
  • Generates placeholder images
  • (Optional: Fetches from Pexels API)
      ↓
[TTS Service]
  • Converts sentences to speech (gTTS)
  • Saves as MP3 files
      ↓
[Video Generator Service]
  • Combines images + audio (MoviePy)
  • Adds fade transitions
  • Exports as MP4
      ↓
Final Video (MP4)
```

### Key Components

#### 1. **text_processing.py**
- Splits text into sentences using NLTK's `sent_tokenize`
- Extracts keywords by removing stopwords
- Returns structured data: `[{sentence, keywords}, ...]`

#### 2. **image_fetcher.py**
- Creates placeholder images with gradient backgrounds
- Displays keywords as overlay text
- Optional: Can fetch real images from Pexels API

#### 3. **tts_service.py**
- Converts text to natural-sounding speech
- Uses Google's Text-to-Speech engine
- Calculates audio duration for video timing

#### 4. **video_generator.py**
- Creates video clips from images
- Syncs audio narration with visuals
- Applies fade-in/fade-out transitions
- Exports final video as MP4

#### 5. **app.py**
- Flask web server handling HTTP requests
- Orchestrates all services
- Manages file cleanup and responses

---

## 🔑 API Configuration (Optional)

### Using Pexels API for Real Images

1. **Get API Key**:
   - Visit: https://www.pexels.com/api/
   - Sign up for free account
   - Copy your API key

2. **Set Environment Variable**:

   **Windows (PowerShell):**
   ```powershell
   $env:PEXELS_API_KEY="your_api_key_here"
   ```

   **Mac/Linux:**
   ```bash
   export PEXELS_API_KEY="your_api_key_here"
   ```

3. **Or modify** `app.py`:
   ```python
   image_fetcher = ImageFetcher(api_key="your_api_key_here")
   ```

**Note:** If no API key is provided, the application will automatically use placeholder images.

---

## 🎓 Academic Considerations

### Why This Project is Suitable for College Demos

#### 1. **Demonstrates AI Concepts**
- Natural Language Processing (NLP)
- Machine Learning workflow (data → processing → output)
- Automation and pipeline design

#### 2. **Multi-Disciplinary Approach**
- Backend development (Flask)
- Frontend design (HTML/CSS/JS)
- Multimedia processing
- API integration

#### 3. **Practical Application**
- Real-world use case (content creation)
- Solves actual problem (text-to-video conversion)
- Demonstrates end-to-end solution

#### 4. **Scalable Learning**
- Modular design allows easy feature additions
- Clear separation of concerns
- Well-documented code

### Project Report Highlights

When writing your project report, emphasize:

1. **Problem Statement**: Automating video creation for content creators
2. **Objectives**: Build basic AI-powered text-to-video pipeline
3. **Methodology**: NLP → Image Generation → TTS → Video Compilation
4. **Tools & Technologies**: Python, Flask, NLTK, MoviePy, gTTS
5. **Results**: Successfully generates videos from text input
6. **Limitations**: Basic keyword matching, placeholder images, simple transitions
7. **Future Scope**: See section below

---

## 🚀 Future Enhancements

### Potential Improvements for Advanced Projects

#### Level 1 (Easy)
- ✨ Add background music selection
- ✨ Support multiple languages
- ✨ Custom video resolution settings
- ✨ Progress bar for video generation
- ✨ Video preview before download

#### Level 2 (Intermediate)
- 🔥 User authentication and video history
- 🔥 Multiple TTS voice options
- 🔥 Custom image upload for scenes
- 🔥 Text overlay on video scenes
- 🔥 Video templates and themes

#### Level 3 (Advanced)
- 🚀 Integration with OpenAI DALL-E for image generation
- 🚀 Advanced NLP with sentiment analysis
- 🚀 Automatic subtitle generation
- 🚀 Video editing capabilities (trim, merge)
- 🚀 Cloud deployment (AWS, Heroku)
- 🚀 Mobile app version
- 🚀 Real AI models for scene understanding

### Research Extensions

- Use **BERT/GPT models** for better keyword extraction
- Implement **Stable Diffusion** for custom image generation
- Add **facial animation** for avatar narration
- Integrate **video analytics** and engagement metrics

---

## 🐛 Troubleshooting

### Common Issues and Solutions

#### Issue 1: "Module not found" Error
```bash
# Solution: Reinstall requirements
pip install -r requirements.txt
```

#### Issue 7: `audioop` / `pydub` import errors (Windows or some Python builds)
Sometimes the `audioop` C-extension is missing in certain Python builds which causes `pydub` to fail on import. The project includes a fallback: if `pydub` isn't usable, `services/tts_service.py` will use `moviepy` to read audio duration.

Quick fixes:
- Ensure `pydub` is installed: `pip install pydub`
- Install `ffmpeg` (required by `moviepy`) if audio reading fails: https://ffmpeg.org/download.html
- If you see errors installing optional packages, run `pip install -r requirements.txt` again after removing any invalid entries

#### Issue 2: NLTK Data Not Found
```python
# Solution: Download NLTK data manually
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords')"
```

#### Issue 3: Video Generation Fails
- **Check**: Do you have internet connection? (gTTS needs it)
- **Check**: Is there enough disk space?
- **Try**: Restart the Flask server

#### Issue 4: FFmpeg Not Found
```bash
# Solution: Reinstall imageio-ffmpeg
pip install --force-reinstall imageio-ffmpeg
```

#### Issue 5: Slow Video Generation
- **Normal**: First video may take 1-2 minutes
- **Reduce**: Use shorter text (2-3 sentences)
- **Hardware**: Faster CPU helps

#### Issue 6: Port 5000 Already in Use
```bash
# Solution: Change port in app.py
app.run(debug=True, host='0.0.0.0', port=5001)  # Use different port
```

---

## 📝 License

This project is created for **educational purposes** as a college demo/mini-project.

Feel free to:
- ✅ Use for learning and academic projects
- ✅ Modify and extend features
- ✅ Share with classmates and instructors
- ✅ Include in project reports and presentations

**Please note:** 
- This is a demo prototype, not production-ready software
- Credits to open-source libraries used: NLTK, gTTS, MoviePy, Flask
- Pexels API usage subject to their terms of service

---

## 👥 Contributors

- **Your Name** - Initial implementation
- **Institution** - College/University Name
- **Course** - Mini Project / Capstone Project
- **Year** - 2024-2025

---

## 📞 Support

For questions or issues:

1. Check the [Troubleshooting](#troubleshooting) section
2. Review the code comments
3. Consult your project guide/mentor

---

## 🙏 Acknowledgments

- **NLTK** - Natural Language Processing
- **gTTS** - Google Text-to-Speech
- **MoviePy** - Video editing library
- **Flask** - Web framework
- **Pexels** - Free stock photos API
- **Python Community** - For amazing open-source tools

---

## 📊 Project Statistics

- **Lines of Code**: ~800+
- **Files**: 8 Python files + 1 HTML
- **Dependencies**: 15+ packages
- **Development Time**: Suitable for 1-2 week mini-project
- **Difficulty**: Beginner to Intermediate

---

## 🎯 Learning Outcomes

After completing this project, you will understand:

1. ✅ **Web Development**: Flask routing, templates, REST APIs
2. ✅ **NLP Basics**: Tokenization, stopwords, keyword extraction
3. ✅ **API Integration**: Working with external services
4. ✅ **Multimedia Processing**: Audio and video manipulation
5. ✅ **Project Structure**: Modular code organization
6. ✅ **Error Handling**: Graceful failure management
7. ✅ **Full-Stack Development**: Frontend + Backend integration

---

**Made with ❤️ for students by students**

*Happy Coding! 🚀*
