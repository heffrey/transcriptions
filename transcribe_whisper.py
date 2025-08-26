#!/usr/bin/env python3
"""
Whisper-based M4A Audio Transcription Script

This script uses OpenAI's Whisper model for high-quality, fast transcription.
Supports GPU acceleration for much faster processing.

Requirements:
- openai-whisper
- ffmpeg (for audio conversion)
- torch (for GPU support)
"""

import os
import sys
import argparse
import subprocess
import time
from pathlib import Path

def check_whisper_installation():
    """Check if Whisper is installed and working"""
    try:
        import whisper
        print("✓ Whisper is installed")
        return True
    except ImportError:
        print("✗ Whisper not installed. Install with: pip install openai-whisper")
        return False

def check_gpu_availability():
    """Check if GPU is available for Whisper"""
    try:
        import torch
        if torch.cuda.is_available():
            gpu_name = torch.cuda.get_device_name(0)
            gpu_memory = torch.cuda.get_device_properties(0).total_memory / 1024**3
            print(f"✓ GPU available: {gpu_name} ({gpu_memory:.1f}GB)")
            return True
        else:
            print("⚠️  No GPU detected, will use CPU (slower)")
            return False
    except ImportError:
        print("⚠️  PyTorch not installed, will use CPU")
        return False

def convert_m4a_to_mp3(m4a_path, output_path=None):
    """
    Convert M4A file to MP3 format for Whisper.
    Whisper works better with MP3 than WAV.
    
    Args:
        m4a_path (str): Path to the M4A file
        output_path (str): Path for the output MP3 file (optional)
    
    Returns:
        str: Path to the converted MP3 file
    """
    if output_path is None:
        output_path = m4a_path.replace('.m4a', '.mp3')
    
    try:
        # Use ffmpeg to convert M4A to MP3
        cmd = [
            'ffmpeg', '-i', m4a_path, 
            '-acodec', 'mp3', 
            '-ar', '16000', 
            '-ac', '1', 
            '-y', output_path
        ]
        
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            print(f"✓ Converted {m4a_path} to {output_path}")
            return output_path
        else:
            print(f"✗ FFmpeg error: {result.stderr}")
            return None
    
    except FileNotFoundError:
        print("✗ FFmpeg not found. Please install FFmpeg and add it to your PATH.")
        print("Download from: https://ffmpeg.org/download.html")
        return None
    except Exception as e:
        print(f"✗ Error converting M4A to MP3: {e}")
        return None

def transcribe_with_whisper(audio_path, model_size="base", device="auto"):
    """
    Transcribe audio using Whisper.
    
    Args:
        audio_path (str): Path to the audio file
        model_size (str): Whisper model size (tiny, base, small, medium, large)
        device (str): Device to use (auto, cpu, cuda)
    
    Returns:
        str: Transcribed text
    """
    try:
        import whisper
        import torch
        
        # Auto-detect device if needed
        if device == "auto":
            if torch.cuda.is_available():
                device = "cuda"
                print(f"✓ Using GPU: {torch.cuda.get_device_name(0)}")
            else:
                device = "cpu"
                print("⚠️  Using CPU (no GPU detected)")
        
        print(f"🔄 Loading Whisper model: {model_size} on {device}")
        model = whisper.load_model(model_size, device=device)
        
        print(f"🎤 Transcribing with Whisper...")
        result = model.transcribe(audio_path)
        
        return result["text"]
    
    except Exception as e:
        print(f"✗ Error with Whisper transcription: {e}")
        return None

def save_transcription(text, output_path):
    """
    Save transcription to a text file.
    
    Args:
        text (str): Transcribed text
        output_path (str): Path to save the transcription
    """
    try:
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(text)
        print(f"✓ Transcription saved to: {output_path}")
    except Exception as e:
        print(f"✗ Error saving transcription: {e}")

def get_audio_duration(audio_path):
    """Get audio duration in seconds using ffprobe"""
    try:
        cmd = [
            'ffprobe', '-v', 'quiet', '-show_entries', 
            'format=duration', '-of', 'csv=p=0', audio_path
        ]
        result = subprocess.run(cmd, capture_output=True, text=True)
        if result.returncode == 0:
            return float(result.stdout.strip())
        return None
    except:
        return None

def main():
    parser = argparse.ArgumentParser(description="Transcribe M4A audio files using Whisper")
    parser.add_argument("input_file", help="Path to the M4A file")
    parser.add_argument("-o", "--output", help="Output text file path")
    parser.add_argument("-m", "--model", choices=["tiny", "base", "small", "medium", "large"], 
                       default="base", help="Whisper model size (default: base)")
    parser.add_argument("-d", "--device", choices=["auto", "cpu", "cuda"], 
                       default="auto", help="Device to use (default: auto)")
    parser.add_argument("--keep-mp3", action="store_true",
                       help="Keep the converted MP3 file")
    
    args = parser.parse_args()
    
    # Check if input file exists
    if not os.path.exists(args.input_file):
        print(f"✗ Input file not found: {args.input_file}")
        sys.exit(1)
    
    # Check Whisper installation
    if not check_whisper_installation():
        sys.exit(1)
    
    # Check GPU availability
    gpu_available = check_gpu_availability()
    
    # Set output path
    if args.output is None:
        args.output = args.input_file.replace('.m4a', '_transcription.txt')
    
    print(f"🎵 Processing: {args.input_file}")
    start_time = time.time()
    
    # Convert M4A to MP3 for Whisper
    mp3_path = convert_m4a_to_mp3(args.input_file)
    
    if not mp3_path:
        print("✗ Failed to convert audio file")
        sys.exit(1)
    
    # Get audio duration
    duration = get_audio_duration(mp3_path)
    if duration:
        print(f"📊 Audio duration: {duration:.1f} seconds")
    
    # Transcribe using Whisper
    text = transcribe_with_whisper(mp3_path, args.model, args.device)
    
    if text:
        elapsed_time = time.time() - start_time
        print(f"\n📝 Whisper transcription completed in {elapsed_time:.1f} seconds")
        print("-" * 50)
        print(text)
        print("-" * 50)
        
        # Save transcription
        save_transcription(text, args.output)
        
        # Clean up MP3 file if not keeping it
        if not args.keep_mp3 and os.path.exists(mp3_path):
            os.remove(mp3_path)
            print(f"✓ Cleaned up temporary MP3 file: {mp3_path}")
    else:
        print("✗ Transcription failed")
        sys.exit(1)

if __name__ == "__main__":
    main() 