"""
AI Text-to-Video Converter
Flask web application for converting text to video
"""

import os
import shutil
from datetime import datetime
from flask import Flask, render_template, request, jsonify, send_file, url_for

# Import our custom services
from services.text_processing import TextProcessor
from services.image_fetcher import ImageFetcher
from services.tts_service import TTSService
from services.video_generator import VideoGenerator


app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max request size

# Initialize services
text_processor = TextProcessor()
image_fetcher = ImageFetcher()  # Will use placeholder images by default
tts_service = TTSService()
video_generator = VideoGenerator()

# Define paths
STATIC_DIR = os.path.join(os.path.dirname(__file__), 'static')
IMAGES_DIR = os.path.join(STATIC_DIR, 'images')
AUDIO_DIR = os.path.join(STATIC_DIR, 'audio')
VIDEO_DIR = os.path.join(STATIC_DIR, 'video')

# Ensure directories exist
for directory in [IMAGES_DIR, AUDIO_DIR, VIDEO_DIR]:
    os.makedirs(directory, exist_ok=True)


def cleanup_old_files():
    """
    Clean up old generated files to save disk space
    """
    try:
        for directory in [IMAGES_DIR, AUDIO_DIR]:
            if os.path.exists(directory):
                for filename in os.listdir(directory):
                    file_path = os.path.join(directory, filename)
                    if os.path.isfile(file_path):
                        os.remove(file_path)
    except Exception as e:
        print(f"Warning: Could not cleanup files: {e}")


@app.route('/')
def index():
    """
    Render the main page
    """
    return render_template('index.html')


@app.route('/generate', methods=['POST'])
def generate_video():
    """
    Main endpoint to generate video from text
    """
    try:
        # Get input text
        data = request.get_json()
        input_text = data.get('text', '').strip()
        
        if not input_text:
            return jsonify({
                'success': False,
                'error': 'Please provide some text'
            }), 400
        
        print("\n" + "="*60)
        print("🚀 STARTING TEXT-TO-VIDEO CONVERSION")
        print("="*60)
        print(f"Input text: {input_text[:100]}...")
        
        # Clean up old files
        cleanup_old_files()
        
        # Step 1: Process text
        print("\n📝 Step 1: Processing text...")
        processed_data = text_processor.process_text(input_text)
        
        if not processed_data:
            return jsonify({
                'success': False,
                'error': 'Could not process text. Please provide valid sentences.'
            }), 400
        
        print(f"✓ Extracted {len(processed_data)} sentences")
        
        # Step 2: Fetch images
        print("\n🖼️  Step 2: Fetching images...")
        for i, item in enumerate(processed_data, 1):
            image_filename = f"scene_{i}.jpg"
            image_path = os.path.join(IMAGES_DIR, image_filename)
            
            keywords = item['keywords']
            image_fetcher.fetch_image(keywords, image_path)
            item['image_path'] = image_path
        
        print(f"✓ Generated {len(processed_data)} images")
        
        # Step 3: Generate audio narration
        print("\n🔊 Step 3: Generating audio narration...")
        for i, item in enumerate(processed_data, 1):
            audio_filename = f"narration_{i}.mp3"
            audio_path = os.path.join(AUDIO_DIR, audio_filename)
            
            tts_service.text_to_speech(item['sentence'], audio_path)
            duration = tts_service.get_audio_duration(audio_path)
            
            item['audio_path'] = audio_path
            item['duration'] = duration
        
        print(f"✓ Generated {len(processed_data)} audio files")
        
        # Step 4: Create scenes data for video
        scenes_data = [
            {
                'image_path': item['image_path'],
                'audio_path': item['audio_path'],
                'duration': item['duration']
            }
            for item in processed_data
        ]
        
        # Step 5: Generate video
        print("\n🎬 Step 4: Creating video...")
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        video_filename = f"video_{timestamp}.mp4"
        video_path = os.path.join(VIDEO_DIR, video_filename)
        
        video_generator.generate_video(scenes_data, video_path)
        
        # Return success response
        video_url = url_for('static', filename=f'video/{video_filename}')
        
        return jsonify({
            'success': True,
            'video_url': video_url,
            'video_path': video_path,
            'scenes_count': len(processed_data),
            'message': 'Video generated successfully!'
        })
        
    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}")
        import traceback
        traceback.print_exc()
        
        return jsonify({
            'success': False,
            'error': f'An error occurred: {str(e)}'
        }), 500


@app.route('/download/<filename>')
def download_video(filename):
    """
    Download the generated video
    """
    try:
        video_path = os.path.join(VIDEO_DIR, filename)
        
        if not os.path.exists(video_path):
            return jsonify({
                'success': False,
                'error': 'Video not found'
            }), 404
        
        return send_file(
            video_path,
            as_attachment=True,
            download_name=filename,
            mimetype='video/mp4'
        )
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/health')
def health():
    """
    Health check endpoint
    """
    return jsonify({
        'status': 'healthy',
        'service': 'Text-to-Video AI Converter'
    })


if __name__ == '__main__':
    print("\n" + "="*60)
    print("🎯 AI TEXT-TO-VIDEO CONVERTER")
    print("="*60)
    print("Starting Flask server...")
    print("Open your browser and navigate to: http://127.0.0.1:5000")
    print("="*60 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
