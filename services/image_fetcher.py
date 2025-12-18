"""
Image Fetcher Service
Fetches stock images based on keywords using Pexels API
Falls back to placeholder images if API fails or key is missing
"""

import os
import requests
from PIL import Image, ImageDraw, ImageFont
import io


class ImageFetcher:
    """
    Fetches images from Pexels API or generates placeholder images
    """
    
    def __init__(self, api_key=None):
        """
        Initialize with optional Pexels API key
        
        Args:
            api_key (str): Pexels API key (optional)
        """
        self.api_key = api_key or os.environ.get('PEXELS_API_KEY')
        self.base_url = "https://api.pexels.com/v1/search"
        self.headers = {
            'Authorization': self.api_key
        } if self.api_key else None
    
    def fetch_image(self, keywords, output_path, width=1280, height=720):
        """
        Fetch an image based on keywords
        
        Args:
            keywords (list): List of search keywords
            output_path (str): Path to save the image
            width (int): Image width in pixels
            height (int): Image height in pixels
            
        Returns:
            str: Path to the saved image
        """
        # Try fetching from API first if key is available
        if self.api_key and self.headers:
            try:
                image_path = self._fetch_from_api(keywords, output_path, width, height)
                if image_path:
                    return image_path
            except Exception as e:
                print(f"API fetch failed: {e}, using placeholder")
        
        # Fallback to placeholder
        return self._create_placeholder(keywords, output_path, width, height)
    
    def _fetch_from_api(self, keywords, output_path, width, height):
        """
        Fetch image from Pexels API
        
        Args:
            keywords (list): Search keywords
            output_path (str): Save path
            width (int): Image width
            height (int): Image height
            
        Returns:
            str: Path to saved image or None if failed
        """
        # Create search query from keywords
        query = ' '.join(keywords)
        
        params = {
            'query': query,
            'per_page': 1,
            'orientation': 'landscape'
        }
        
        response = requests.get(
            self.base_url,
            headers=self.headers,
            params=params,
            timeout=10
        )
        
        if response.status_code == 200:
            data = response.json()
            
            if data.get('photos') and len(data['photos']) > 0:
                # Get the first photo's large URL
                photo_url = data['photos'][0]['src']['large']
                
                # Download the image
                img_response = requests.get(photo_url, timeout=10)
                
                if img_response.status_code == 200:
                    # Open and resize image
                    img = Image.open(io.BytesIO(img_response.content))
                    img = img.resize((width, height), Image.LANCZOS)
                    img = img.convert('RGB')
                    
                    # Save image
                    img.save(output_path)
                    print(f"✓ Fetched image for: {query}")
                    return output_path
        
        return None
    
    def _create_placeholder(self, keywords, output_path, width, height):
        """
        Create a placeholder image with text
        
        Args:
            keywords (list): Keywords to display on image
            output_path (str): Save path
            width (int): Image width
            height (int): Image height
            
        Returns:
            str: Path to saved image
        """
        # Create a gradient background
        img = Image.new('RGB', (width, height), color='#2C3E50')
        draw = ImageDraw.Draw(img)
        
        # Add gradient effect (simple vertical gradient)
        for y in range(height):
            r = int(44 + (74 - 44) * y / height)
            g = int(62 + (96 - 62) * y / height)
            b = int(80 + (108 - 80) * y / height)
            draw.line([(0, y), (width, y)], fill=(r, g, b))
        
        # Add text
        text = ' '.join(keywords).upper() if keywords else 'PLACEHOLDER'
        
        # Try to use a system font, fallback to default
        try:
            font = ImageFont.truetype("arial.ttf", 60)
        except:
            font = ImageFont.load_default()
        
        # Calculate text position (center)
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        
        x = (width - text_width) // 2
        y = (height - text_height) // 2
        
        # Draw text with shadow effect
        draw.text((x + 2, y + 2), text, fill='#000000', font=font)
        draw.text((x, y), text, fill='#ECF0F1', font=font)
        
        # Save image
        img.save(output_path)
        print(f"✓ Created placeholder for: {text}")
        return output_path


# Testing function
if __name__ == "__main__":
    fetcher = ImageFetcher()
    
    # Test placeholder generation
    test_keywords = ['artificial', 'intelligence']
    output = "test_image.jpg"
    
    result = fetcher.fetch_image(test_keywords, output)
    print(f"\nImage saved to: {result}")
