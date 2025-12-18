"""
Text-to-Speech Service
Converts text sentences into audio narration using Google TTS (gTTS)
"""

import os
from gtts import gTTS

# pydub's AudioSegment relies on the native 'audioop' module on some platforms.
# Attempt to use pydub if available; otherwise fall back to moviepy for audio duration.
try:
    from pydub import AudioSegment
    _PYDUB_AVAILABLE = True
except Exception:
    _PYDUB_AVAILABLE = False

# moviepy is available in the project and can be used as a fallback to read audio duration
from moviepy.editor import AudioFileClip


class TTSService:
    """
    Text-to-Speech service for generating audio narration
    """
    
    def __init__(self, language='en', slow=False):
        """
        Initialize TTS service
        
        Args:
            language (str): Language code (default: 'en' for English)
            slow (bool): Whether to use slow speech rate
        """
        self.language = language
        self.slow = slow
    
    def text_to_speech(self, text, output_path):
        """
        Convert text to speech and save as MP3
        
        Args:
            text (str): Text to convert
            output_path (str): Path to save the audio file
            
        Returns:
            str: Path to the saved audio file
        """
        if not text or not text.strip():
            raise ValueError("Text cannot be empty")
        
        try:
            # Generate speech using gTTS
            tts = gTTS(text=text, lang=self.language, slow=self.slow)
            
            # Save to file
            tts.save(output_path)
            
            print(f"✓ Generated audio: {os.path.basename(output_path)}")
            return output_path
            
        except Exception as e:
            print(f"✗ Error generating speech: {e}")
            raise
    
    def get_audio_duration(self, audio_path):
        """
        Get the duration of an audio file in seconds
        
        Args:
            audio_path (str): Path to audio file
            
        Returns:
            float: Duration in seconds
        """
        try:
            if _PYDUB_AVAILABLE:
                audio = AudioSegment.from_mp3(audio_path)
                duration = len(audio) / 1000.0  # Convert milliseconds to seconds
                return duration
            else:
                # Fallback to moviepy's AudioFileClip (doesn't require audioop)
                clip = AudioFileClip(audio_path)
                duration = clip.duration
                clip.close()
                return duration
        except Exception as e:
            print(f"Warning: Could not get audio duration: {e}")
            return 5.0  # Default fallback duration
    
    def batch_convert(self, sentences, output_dir):
        """
        Convert multiple sentences to speech files
        
        Args:
            sentences (list): List of text sentences
            output_dir (str): Directory to save audio files
            
        Returns:
            list: List of dictionaries with sentence and audio path
            Example: [
                {'sentence': 'Hello', 'audio_path': 'path/to/audio1.mp3', 'duration': 2.5},
                ...
            ]
        """
        results = []
        
        # Create output directory if it doesn't exist
        os.makedirs(output_dir, exist_ok=True)
        
        for i, sentence in enumerate(sentences, 1):
            if not sentence.strip():
                continue
            
            # Generate output filename
            output_path = os.path.join(output_dir, f"narration_{i}.mp3")
            
            try:
                # Convert to speech
                self.text_to_speech(sentence, output_path)
                
                # Get duration
                duration = self.get_audio_duration(output_path)
                
                results.append({
                    'sentence': sentence,
                    'audio_path': output_path,
                    'duration': duration
                })
                
            except Exception as e:
                print(f"✗ Failed to process sentence {i}: {e}")
                continue
        
        return results


# Testing function
if __name__ == "__main__":
    tts = TTSService()
    
    # Test single conversion
    test_text = "Artificial intelligence is transforming the world."
    output = "test_audio.mp3"
    
    try:
        result = tts.text_to_speech(test_text, output)
        print(f"\nAudio saved to: {result}")
        
        duration = tts.get_audio_duration(result)
        print(f"Duration: {duration:.2f} seconds")
        
    except Exception as e:
        print(f"Error: {e}")
