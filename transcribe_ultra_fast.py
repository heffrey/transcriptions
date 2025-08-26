#!/usr/bin/env python3
"""
Ultra-Fast M4A Audio Transcription Script

This script uses optimized Vosk settings and smaller chunks for maximum speed.
Best for quick transcriptions where speed is more important than perfect accuracy.

Requirements:
- vosk
- ffmpeg (for audio conversion)
"""

import os
import sys
import argparse
import subprocess
import json
import threading
import time
from pathlib import Path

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

def get_audio_duration(wav_path):
    """Get audio duration in seconds using ffprobe"""
    try:
        cmd = [
            'ffprobe', '-v', 'quiet', '-show_entries', 
            'format=duration', '-of', 'csv=p=0', wav_path
        ]
        result = subprocess.run(cmd, capture_output=True, text=True)
        if result.returncode == 0:
            return float(result.stdout.strip())
        return None
    except:
        return None

def transcribe_chunk_fast(audio_data, model, chunk_id):
    """
    Transcribe a single audio chunk with optimized settings.
    
    Args:
        audio_data (bytes): Audio data for this chunk
        model: Vosk model instance
        chunk_id (int): Chunk identifier
    
    Returns:
        tuple: (chunk_id, transcription_text)
    """
    try:
        import vosk
        # Use optimized settings for speed
        rec = vosk.KaldiRecognizer(model, 16000)
        
        # Set faster decoding parameters
        rec.SetWords(False)  # Don't include word timing
        rec.SetMaxAlternatives(1)  # Only get best result
        
        rec.AcceptWaveform(audio_data)
        result = json.loads(rec.FinalResult())
        return (chunk_id, result.get("text", ""))
    except Exception as e:
        print(f"✗ Error transcribing chunk {chunk_id}: {e}")
        return (chunk_id, "")

def transcribe_with_vosk_ultra_fast(wav_path, model_path=None, chunk_duration=10):
    """
    Ultra-fast transcription using Vosk with optimized settings.
    
    Args:
        wav_path (str): Path to the WAV file
        model_path (str): Path to Vosk model (optional)
        chunk_duration (int): Duration of each chunk in seconds
    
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
            model_path = "vosk-model-en-us-0.22"
        
        if not os.path.exists(model_path):
            print(f"✗ Vosk model not found at {model_path}")
            print("Download a model from: https://alphacephei.com/vosk/models")
            return None
        
        print(f"🔄 Loading Vosk model: {model_path}")
        model = vosk.Model(model_path)
        
        # Get audio duration
        duration = get_audio_duration(wav_path)
        if duration:
            print(f"📊 Audio duration: {duration:.1f} seconds")
        
        # Read the entire audio file
        with open(wav_path, "rb") as wf:
            audio_data = wf.read()
        
        # Calculate chunk size (16kHz, 16-bit, mono = 32000 bytes per second)
        bytes_per_second = 16000 * 2  # 16-bit = 2 bytes
        chunk_size = int(chunk_duration * bytes_per_second)
        
        # Split audio into chunks
        chunks = []
        for i in range(0, len(audio_data), chunk_size):
            chunk = audio_data[i:i + chunk_size]
            if len(chunk) > 0:
                chunks.append((i // chunk_size, chunk))
        
        print(f"⚡ Processing {len(chunks)} chunks of {chunk_duration}s each (ultra-fast mode)...")
        
        # Process chunks with threading
        results = []
        threads = []
        
        for chunk_id, chunk_data in chunks:
            thread = threading.Thread(
                target=lambda: results.append(
                    transcribe_chunk_fast(chunk_data, model, chunk_id)
                )
            )
            threads.append(thread)
            thread.start()
        
        # Wait for all threads to complete
        for thread in threads:
            thread.join()
        
        # Sort results by chunk_id and combine
        results.sort(key=lambda x: x[0])
        combined_text = " ".join([text for _, text in results if text.strip()])
        
        return combined_text
    
    except Exception as e:
        print(f"✗ Error with ultra-fast Vosk transcription: {e}")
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
    parser = argparse.ArgumentParser(description="Ultra-fast transcription of M4A audio files")
    parser.add_argument("input_file", help="Path to the M4A file")
    parser.add_argument("-o", "--output", help="Output text file path")
    parser.add_argument("--model", help="Path to Vosk model directory")
    parser.add_argument("--chunk-duration", type=int, default=10,
                       help="Duration of each chunk in seconds (default: 10)")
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
    start_time = time.time()
    
    # Convert M4A to WAV using ffmpeg
    wav_path = convert_m4a_to_wav_with_ffmpeg(args.input_file)
    
    if not wav_path:
        print("✗ Failed to convert audio file")
        sys.exit(1)
    
    # Transcribe using ultra-fast Vosk
    text = transcribe_with_vosk_ultra_fast(wav_path, args.model, args.chunk_duration)
    
    if text:
        elapsed_time = time.time() - start_time
        print(f"\n⚡ Ultra-fast transcription completed in {elapsed_time:.1f} seconds")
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
        sys.exit(1)

if __name__ == "__main__":
    main() 