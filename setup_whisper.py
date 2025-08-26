#!/usr/bin/env python3
"""
Whisper Setup Script

This script installs Whisper with GPU support and tests the installation.
"""

import subprocess
import sys
import os

def install_whisper():
    """Install Whisper with GPU support"""
    
    print("🎤 Whisper Setup")
    print("=" * 30)
    
    # Check if CUDA is available
    try:
        import torch
        if torch.cuda.is_available():
            print("✓ CUDA detected, installing GPU version")
            cuda_version = torch.version.cuda
            print(f"   CUDA version: {cuda_version}")
        else:
            print("⚠️  No CUDA detected, installing CPU version")
    except ImportError:
        print("⚠️  PyTorch not installed, will install CPU version")
    
    # Install Whisper
    print("\n📦 Installing Whisper...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "openai-whisper"])
        print("✓ Whisper installed successfully!")
    except subprocess.CalledProcessError as e:
        print(f"✗ Failed to install Whisper: {e}")
        return False
    
    # Install PyTorch with CUDA if available
    try:
        import torch
        if torch.cuda.is_available():
            print("\n📦 Installing PyTorch with CUDA support...")
            # Install PyTorch with CUDA
            subprocess.check_call([
                sys.executable, "-m", "pip", "install", 
                "torch", "torchvision", "torchaudio", 
                "--index-url", "https://download.pytorch.org/whl/cu118"
            ])
            print("✓ PyTorch with CUDA installed!")
        else:
            print("\n📦 Installing PyTorch (CPU version)...")
            subprocess.check_call([sys.executable, "-m", "pip", "install", "torch"])
            print("✓ PyTorch installed!")
    except Exception as e:
        print(f"⚠️  PyTorch installation issue: {e}")
    
    return True

def test_whisper():
    """Test Whisper installation"""
    
    print("\n🧪 Testing Whisper installation...")
    
    try:
        import whisper
        print("✓ Whisper imported successfully")
        
        # Test model loading
        print("🔄 Testing model loading...")
        model = whisper.load_model("tiny")
        print("✓ Tiny model loaded successfully")
        
        # Test GPU availability
        try:
            import torch
            if torch.cuda.is_available():
                gpu_name = torch.cuda.get_device_name(0)
                gpu_memory = torch.cuda.get_device_properties(0).total_memory / 1024**3
                print(f"✓ GPU available: {gpu_name} ({gpu_memory:.1f}GB)")
                
                # Test GPU model loading
                print("🔄 Testing GPU model loading...")
                model_gpu = whisper.load_model("tiny", device="cuda")
                print("✓ GPU model loaded successfully")
            else:
                print("⚠️  No GPU detected, will use CPU")
        except Exception as e:
            print(f"⚠️  GPU test failed: {e}")
        
        return True
        
    except Exception as e:
        print(f"✗ Whisper test failed: {e}")
        return False

def show_usage():
    """Show usage examples"""
    
    print("\n📖 Usage Examples:")
    print("=" * 30)
    
    print("\n🚀 Fast transcription (GPU):")
    print("   python transcribe_whisper.py Recording.m4a -d cuda")
    
    print("\n⚡ Ultra-fast (tiny model):")
    print("   python transcribe_whisper.py Recording.m4a -m tiny -d cuda")
    
    print("\n🎯 High accuracy (large model):")
    print("   python transcribe_whisper.py Recording.m4a -m large -d cuda")
    
    print("\n💻 CPU fallback:")
    print("   python transcribe_whisper.py Recording.m4a -d cpu")
    
    print("\n📊 Model comparison:")
    print("   tiny:    ~1GB RAM, fastest, lower accuracy")
    print("   base:    ~1GB RAM, fast, good accuracy")
    print("   small:   ~2GB RAM, medium, better accuracy")
    print("   medium:  ~5GB RAM, slower, high accuracy")
    print("   large:   ~10GB RAM, slowest, best accuracy")

if __name__ == "__main__":
    print("🎤 Whisper Setup for GPU-Accelerated Transcription")
    print("=" * 50)
    
    if install_whisper():
        if test_whisper():
            print("\n✅ Whisper setup complete!")
            show_usage()
        else:
            print("\n❌ Whisper test failed")
    else:
        print("\n❌ Whisper installation failed") 