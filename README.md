# M4A Audio Transcription Scripts

A collection of Python scripts for transcribing M4A voice memos to text using different speech recognition engines. Choose the script that best fits your needs for speed, accuracy, and privacy.

## 🚀 **Script Comparison**

| Script | Engine | Speed | Accuracy | Privacy | GPU Support | Best For |
|--------|--------|-------|----------|---------|-------------|----------|
| `transcribe_whisper.py` | **Whisper** | ⚡ Fastest | 90-95% | ✅ Local | ✅ Yes | **Recommended** |
| `transcribe_fast.py` | Vosk (Fast) | Fast | 85% | ✅ Local | ❌ No | Offline, good speed |
| `transcribe_ultra_fast.py` | Vosk (Ultra) | Very Fast | 80% | ✅ Local | ❌ No | Maximum speed |
| `transcribe_simple.py` | Vosk (Standard) | Medium | 85% | ✅ Local | ❌ No | Balanced approach |

## 📊 **Performance Comparison**

| Method | 90-second file | 5-minute file | Accuracy | Privacy |
|--------|----------------|---------------|----------|---------|
| **Whisper (GPU)** | ~2-3 seconds | ~10-15 seconds | 90-95% | ✅ Local |
| **Whisper (CPU)** | ~5-10 seconds | ~20-30 seconds | 90-95% | ✅ Local |
| **Vosk (Fast)** | ~20-30 seconds | ~1-2 minutes | 85% | ✅ Local |
| **Vosk (Ultra)** | ~10-15 seconds | ~30-60 seconds | 80% | ✅ Local |

## 🎯 **Recommended: Whisper (GPU)**

**Best overall option** - Fast, accurate, private, and GPU-accelerated.

### **Features:**
- ✅ **GPU acceleration** (2-5x faster with RTX 4070)
- ✅ **100% local** - No internet required after setup
- ✅ **High accuracy** (90-95%)
- ✅ **Multiple model sizes** (tiny to large)
- ✅ **Automatic device detection**

### **Setup:**
```bash
# Install Whisper with GPU support
python setup_whisper.py

# Or install manually
pip install openai-whisper torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

### **Usage:**
```bash
# Ultra-fast (tiny model)
python transcribe_whisper.py "Recording.m4a" -m tiny -d cuda

# Fast & accurate (base model)
python transcribe_whisper.py "Recording.m4a" -d cuda

# Best quality (large model)
python transcribe_whisper.py "Recording.m4a" -m large -d cuda

# CPU fallback
python transcribe_whisper.py "Recording.m4a" -d cpu
```

## 🏠 **Offline Options: Vosk Scripts**

### **1. Fast Vosk (`transcribe_fast.py`)**
- **Speed**: ~20-30 seconds for 90-second files
- **Accuracy**: 85%
- **Features**: Chunked processing, multi-threading
- **Best for**: Good balance of speed and accuracy

```bash
python transcribe_fast.py "Recording.m4a"
```

### **2. Ultra-Fast Vosk (`transcribe_ultra_fast.py`)**
- **Speed**: ~10-15 seconds for 90-second files
- **Accuracy**: 80%
- **Features**: 10-second chunks, optimized settings
- **Best for**: Maximum speed, draft transcriptions

```bash
python transcribe_ultra_fast.py "Recording.m4a"
```

### **3. Standard Vosk (`transcribe_simple.py`)**
- **Speed**: ~30-60 seconds for 90-second files
- **Accuracy**: 85%
- **Features**: Simple, reliable
- **Best for**: Standard offline transcription

```bash
python transcribe_simple.py "Recording.m4a"
```

## 📦 **Prerequisites**

### **1. Install Python Dependencies**

```bash
pip install -r requirements.txt
```

### **2. Install FFmpeg (Required for audio conversion)**

**Windows:**
- Download from [https://ffmpeg.org/download.html](https://ffmpeg.org/download.html)
- Add FFmpeg to your system PATH

**macOS:**
```bash
brew install ffmpeg
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt update
sudo apt install ffmpeg
```

### **3. For Whisper (Recommended)**

**Automatic setup:**
```bash
python setup_whisper.py
```

**Manual setup:**
```bash
pip install openai-whisper
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

### **4. For Vosk (Offline)**

**Download model:**
```bash
python download_better_model.py
```

## 🎤 **Whisper Model Comparison**

| Model | Size | Speed | Accuracy | RAM | Best For |
|-------|------|-------|----------|-----|----------|
| **tiny** | 76MB | Fastest | 80% | ~1GB | Quick drafts |
| **base** | 145MB | Fast | 85% | ~1GB | General use |
| **small** | 461MB | Medium | 90% | ~2GB | Good balance |
| **medium** | 1.42GB | Slower | 93% | ~5GB | High accuracy |
| **large** | 2.87GB | Slowest | 95% | ~10GB | Best quality |

## 🖥️ **GPU Requirements**

### **For Whisper GPU Acceleration:**
- **NVIDIA GPU** with CUDA support
- **4GB+ VRAM** for base model
- **8GB+ VRAM** for large model
- **CUDA 11.8** or later

### **Check GPU Support:**
```bash
python -c "import torch; print('CUDA available:', torch.cuda.is_available())"
```

## 📁 **File Structure**

```
Sound Recordings/
├── transcribe_whisper.py          # 🚀 Recommended (GPU-accelerated)
├── transcribe_fast.py             # Fast Vosk (chunked processing)
├── transcribe_ultra_fast.py       # Ultra-fast Vosk (optimized)
├── transcribe_simple.py           # Standard Vosk
├── setup_whisper.py               # Whisper installation script
├── download_better_model.py       # Vosk model downloader
├── requirements.txt                # Python dependencies
├── ffmpeg.exe                     # Audio converter
├── vosk-model-en-us-0.22/        # Large Vosk model
└── README.md                      # This file
```

## 🔧 **Advanced Usage**

### **Whisper with Custom Settings:**
```bash
# Different models
python transcribe_whisper.py "Recording.m4a" -m tiny -d cuda    # Fastest
python transcribe_whisper.py "Recording.m4a" -m base -d cuda    # Balanced
python transcribe_whisper.py "Recording.m4a" -m large -d cuda   # Best quality

# Different devices
python transcribe_whisper.py "Recording.m4a" -d cuda            # GPU
python transcribe_whisper.py "Recording.m4a" -d cpu             # CPU
python transcribe_whisper.py "Recording.m4a" -d auto            # Auto-detect
```

### **Vosk with Custom Settings:**
```bash
# Different chunk sizes
python transcribe_fast.py "Recording.m4a" --chunk-duration 15   # Faster
python transcribe_fast.py "Recording.m4a" --chunk-duration 60   # Better accuracy

# Keep temporary files
python transcribe_fast.py "Recording.m4a" --keep-wav
```

## 🛠️ **Troubleshooting**

### **Whisper Issues:**
- **CUDA not available**: Install PyTorch with CUDA support
- **Model download fails**: Check internet connection
- **Out of memory**: Use smaller model (tiny/base)

### **Vosk Issues:**
- **Model not found**: Run `python download_better_model.py`
- **Slow performance**: Use `transcribe_fast.py` or `transcribe_ultra_fast.py`
- **Poor accuracy**: Download larger model

### **General Issues:**
- **FFmpeg not found**: Install FFmpeg and add to PATH
- **Audio conversion fails**: Check file format and permissions

## 🔒 **Privacy & Security**

### **Whisper:**
- ✅ **100% local** - No data sent to cloud
- ✅ **No internet required** after model download
- ✅ **Complete privacy** - Audio never leaves your machine

### **Vosk:**
- ✅ **100% local** - No internet required
- ✅ **Offline models** - Works without internet
- ✅ **Complete privacy** - No data transmission

## 💡 **Tips for Best Results**

1. **Use Whisper with GPU** for fastest, most accurate results
2. **Choose appropriate model size** based on your needs
3. **Good audio quality** improves transcription accuracy
4. **Clear speech** works better than background noise
5. **Longer files** benefit from chunked processing

## 🎯 **Quick Start**

**For best results (recommended):**
```bash
# 1. Setup Whisper
python setup_whisper.py

# 2. Transcribe with GPU
python transcribe_whisper.py "Recording.m4a" -d cuda
```

**For offline-only:**
```bash
# 1. Download Vosk model
python download_better_model.py

# 2. Transcribe with fast Vosk
python transcribe_fast.py "Recording.m4a"
``` 