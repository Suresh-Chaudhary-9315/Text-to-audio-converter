# 🎙️ VoxAI Audio Studio — Enterprise-Grade TTS Web App

VoxAI Audio Studio is a premium, SaaS-style Text-to-Speech (TTS) web application built using Python, Streamlit, and Microsoft’s Advanced Neural Cloud Engine. It provides a lightning-fast, glassmorphism dark-themed dashboard allowing users to convert script manuscripts into high-fidelity male and female voices across multiple languages instantly.

## ✨ Key Features
- **True Gender Modulation:** Alternate flawlessly between high-fidelity Male and Female voice tracks.
- **Multilingual Support:** Instantly render scripts across English (US), English (India), Hindi, and Spanish.
- **Native Player Calibration:** Adjust audio pacing and download high-quality `.mp3` master files directly via the browser's native capabilities.
- **Zero-Dependency Buffering:** Bypasses disk write operations using in-memory virtual byte streams (`io.BytesIO`) and Base64 structures for absolute stability.
- **SaaS Dark Mode Interface:** Tailored custom CSS featuring liquid neon gradients, smooth hover liftoff animations, and dynamic live performance timers.

## 🚀 Execution Guide

### 1. Initialize Requirements
Make sure your system terminal points to a stable local interpreter (Python 3.11 or 3.12 recommended), then run:
```bash
pip install -r requirements.txt
```

### 2. Launch Local Environment
Run the Streamlit server dashboard directly from your target storage directory:
```bash
python -m streamlit run "D:\Text to voice converter\ui.py"
```

## 📁 Repository Structure
```text
├── ui.py               # Main application code & custom CSS pipelines
└── requirements.txt    # Production environment package list
```
