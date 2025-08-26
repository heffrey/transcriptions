#!/usr/bin/env python3
"""
Simple M4A Audio Transcription Script

This script transcribes M4A voice memos to text using Vosk.
It avoids pydub dependency issues in Python 3.13 by using ffmpeg directly.

Requirements:
- vosk
- ffmpeg (for audio conversion)
"""

import os
import sys
import argparse
import subprocess
import json
import tempfile

def convert_m4a_to_wav_with_ffmpeg(m4a_path, output_path=None):
    """
    Convert M4A file to WAV format using ffmpeg directly.
    
    Args:
        m4a_path (str): Path to the M4A file
        output_path (str): Path for the output WAV file (optional)
    
    Returns:
        str: Path to the converted WAV file
    """
    if output_path is None:
        output_path = m4a_path.replace('.m4a', '.wav')
    
    try:
        # Use ffmpeg to convert M4A to WAV
        cmd = [
            'ffmpeg', '-i', m4a_path, 
            '-acodec', 'pcm_s16le', 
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
        print(f"✗ Error converting M4A to WAV: {e}")
        return None

def transcribe_with_vosk(wav_path, model_path=None):
    """
    Transcribe audio using Vosk (offline transcription).
    
    Args:
        wav_path (str): Path to the WAV file
        model_path (str): Path to Vosk model (optional)
    
    Returns:
        str: Transcribed text
    """
    try:
        import vosk
    except ImportError:
        print("✗ Vosk not installed. Install it with: pip install vosk")
        return None
    
    try:
        # Initialize Vosk model
        if model_path is None:
            # Use a large English model for better accuracy
            model_path = "vosk-model-en-us-0.22"
        
        if not os.path.exists(model_path):
            print(f"✗ Vosk model not found at {model_path}")
            print("Download a model from: https://alphacephei.com/vosk/models")
            return None
        
        model = vosk.Model(model_path)
        rec = vosk.KaldiRecognizer(model, 16000)
        
        # Read and process audio
        with open(wav_path, "rb") as wf:
            while True:
                data = wf.read(4000)
                if len(data) == 0:
                    break
                rec.AcceptWaveform(data)
        
        result = json.loads(rec.FinalResult())
        return result.get("text", "")
    
    except Exception as e:
        print(f"✗ Error with Vosk transcription: {e}")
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

def main():
    parser = argparse.ArgumentParser(description="Transcribe M4A audio files to text")
    parser.add_argument("input_file", help="Path to the M4A file")
    parser.add_argument("-o", "--output", help="Output text file path")
    parser.add_argument("--model", help="Path to Vosk model directory")
    parser.add_argument("--keep-wav", action="store_true",
                       help="Keep the converted WAV file")
    
    args = parser.parse_args()
    
    # Check if input file exists
    if not os.path.exists(args.input_file):
        print(f"✗ Input file not found: {args.input_file}")
        sys.exit(1)
    
    # Set output path
    if args.output is None:
        args.output = args.input_file.replace('.m4a', '_transcription.txt')
    
    print(f"🎵 Processing: {args.input_file}")
    
    # Convert M4A to WAV using ffmpeg
    wav_path = convert_m4a_to_wav_with_ffmpeg(args.input_file)
    
    if not wav_path:
        print("✗ Failed to convert audio file")
        sys.exit(1)
    
    # Transcribe using Vosk
    text = transcribe_with_vosk(wav_path, args.model)
    
    if text:
        print("\n📝 Transcription:")
        print("-" * 50)
        print(text)
        print("-" * 50)
        
        # Save transcription
        save_transcription(text, args.output)
        
        # Clean up WAV file if not keeping it
        if not args.keep_wav and os.path.exists(wav_path):
            os.remove(wav_path)
            print(f"✓ Cleaned up temporary WAV file: {wav_path}")
    else:
        print("✗ Transcription failed")
        print("\n💡 Tips:")
        print("1. Make sure you have a Vosk model installed")
        print("2. Download a model from: https://alphacephei.com/vosk/models")
        print("3. Extract it to your project directory")
        print("4. The script looks for 'vosk-model-small-en-us-0.15' by default")
        sys.exit(1)

if __name__ == "__main__":
    main() 