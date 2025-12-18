"""
Video Generator Service
Creates video by combining images and audio narration using MoviePy
Includes fade-in/fade-out transitions
"""

import os
# Pillow compatibility shim: Pillow 10 removed Image.ANTIALIAS; alias it to Resampling.LANCZOS
try:
    from PIL import Image as PILImage
    if not hasattr(PILImage, "ANTIALIAS"):
        try:
            PILImage.ANTIALIAS = PILImage.Resampling.LANCZOS
        except Exception:
            PILImage.ANTIALIAS = getattr(PILImage, "LANCZOS", 1)
except Exception:
    PILImage = None

from moviepy.editor import (
    ImageClip, 
    AudioFileClip, 
    concatenate_videoclips, 
    CompositeAudioClip
)
from moviepy.video.fx.fadein import fadein
from moviepy.video.fx.fadeout import fadeout


class VideoGenerator:
    """
    Generates video from images and audio clips
    """
    
    def __init__(self, fps=24, resolution=(1280, 720)):
        """
        Initialize video generator
        
        Args:
            fps (int): Frames per second for output video
            resolution (tuple): Video resolution (width, height)
        """
        self.fps = fps
        self.resolution = resolution
    
    def create_scene(self, image_path, audio_path, duration=None, fade_duration=0.5):
        """
        Create a single scene with image and audio
        
        Args:
            image_path (str): Path to image file
            audio_path (str): Path to audio file
            duration (float): Scene duration (if None, uses audio duration)
            fade_duration (float): Duration of fade transitions
            
        Returns:
            VideoClip: Scene video clip
        """
        try:
            # Load audio to get duration
            audio_clip = AudioFileClip(audio_path)
            
            # Use audio duration if not specified
            if duration is None:
                duration = audio_clip.duration
            
            # Ensure minimum duration
            duration = max(duration, 2.0)
            
            # Create image clip
            image_clip = ImageClip(image_path, duration=duration)
            image_clip = image_clip.set_fps(self.fps)
            
            # Resize to target resolution
            image_clip = image_clip.resize(self.resolution)
            
            # Add audio to video
            image_clip = image_clip.set_audio(audio_clip)
            
            # Apply fade-in and fade-out effects
            image_clip = fadein(image_clip, fade_duration)
            image_clip = fadeout(image_clip, fade_duration)
            
            return image_clip
            
        except Exception as e:
            print(f"✗ Error creating scene: {e}")
            raise
    
    def generate_video(self, scenes_data, output_path):
        """
        Generate complete video from multiple scenes
        
        Args:
            scenes_data (list): List of scene dictionaries
                Example: [
                    {'image_path': 'img1.jpg', 'audio_path': 'audio1.mp3', 'duration': 5.0},
                    ...
                ]
            output_path (str): Path to save the output video
            
        Returns:
            str: Path to the generated video
        """
        if not scenes_data:
            raise ValueError("No scenes data provided")
        
        try:
            print("\n" + "="*50)
            print("🎬 GENERATING VIDEO")
            print("="*50)
            
            clips = []
            
            # Create video clips for each scene
            for i, scene in enumerate(scenes_data, 1):
                print(f"\nProcessing Scene {i}/{len(scenes_data)}...")
                
                image_path = scene.get('image_path')
                audio_path = scene.get('audio_path')
                duration = scene.get('duration')
                
                if not image_path or not audio_path:
                    print(f"✗ Skipping scene {i}: Missing image or audio")
                    continue
                
                if not os.path.exists(image_path):
                    print(f"✗ Skipping scene {i}: Image not found")
                    continue
                
                if not os.path.exists(audio_path):
                    print(f"✗ Skipping scene {i}: Audio not found")
                    continue
                
                # Create scene clip
                clip = self.create_scene(image_path, audio_path, duration)
                clips.append(clip)
                print(f"✓ Scene {i} created ({duration:.2f}s)")
            
            if not clips:
                raise ValueError("No valid clips created")
            
            # Concatenate all clips
            print("\nConcatenating clips...")
            final_video = concatenate_videoclips(clips, method="compose")
            
            # Create output directory if it doesn't exist
            os.makedirs(os.path.dirname(output_path), exist_ok=True)
            
            # Write final video
            print(f"\nWriting video to: {output_path}")
            print("(This may take a few moments...)\n")
            
            final_video.write_videofile(
                output_path,
                fps=self.fps,
                codec='libx264',
                audio_codec='aac',
                temp_audiofile='temp-audio.m4a',
                remove_temp=True,
                logger=None  # Suppress verbose logging
            )
            
            # Close all clips to free resources
            for clip in clips:
                clip.close()
            final_video.close()
            
            print("\n" + "="*50)
            print(f"✅ VIDEO GENERATED SUCCESSFULLY!")
            print(f"📁 Location: {output_path}")
            
            # Get file size
            file_size = os.path.getsize(output_path) / (1024 * 1024)  # Convert to MB
            print(f"📊 Size: {file_size:.2f} MB")
            print(f"⏱️  Duration: {final_video.duration:.2f} seconds")
            print("="*50 + "\n")
            
            return output_path
            
        except Exception as e:
            print(f"\n✗ ERROR GENERATING VIDEO: {e}")
            raise


# Testing function
if __name__ == "__main__":
    generator = VideoGenerator()
    
    # This is a placeholder test - actual testing requires valid image and audio files
    print("VideoGenerator class initialized successfully")
    print("Ready to generate videos from scenes data")
