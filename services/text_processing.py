"""
Text Processing Service
Uses NLP techniques to split text into sentences and extract keywords
"""

import re
import nltk
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.corpus import stopwords
from collections import Counter

# Download required NLTK data (first time setup)
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')


class TextProcessor:
    """
    Processes text input to extract sentences and keywords
    """
    
    def __init__(self):
        self.stop_words = set(stopwords.words('english'))
    
    def split_into_sentences(self, text):
        """
        Split text into individual sentences
        
        Args:
            text (str): Input text paragraph
            
        Returns:
            list: List of sentences
        """
        if not text or not text.strip():
            return []
        
        # Use NLTK sentence tokenizer
        sentences = sent_tokenize(text)
        
        # Clean up sentences
        sentences = [s.strip() for s in sentences if s.strip()]
        
        return sentences
    
    def extract_keywords(self, sentence, max_keywords=3):
        """
        Extract important keywords from a sentence
        
        Args:
            sentence (str): Input sentence
            max_keywords (int): Maximum number of keywords to extract
            
        Returns:
            list: List of keywords
        """
        if not sentence or not sentence.strip():
            return []
        
        # Tokenize words
        words = word_tokenize(sentence.lower())
        
        # Remove stopwords and non-alphabetic words
        filtered_words = [
            word for word in words 
            if word.isalpha() and word not in self.stop_words and len(word) > 2
        ]
        
        # If we have filtered words, return most common ones
        if filtered_words:
            # Count word frequency
            word_freq = Counter(filtered_words)
            keywords = [word for word, _ in word_freq.most_common(max_keywords)]
            return keywords
        
        # Fallback: return first few non-stopword words
        backup_words = [word for word in words if word.isalpha() and len(word) > 2]
        return backup_words[:max_keywords] if backup_words else ['default']
    
    def process_text(self, text):
        """
        Main processing function: splits text and extracts keywords for each sentence
        
        Args:
            text (str): Input text
            
        Returns:
            list: List of dictionaries with sentence and keywords
            Example: [
                {'sentence': 'Hello world', 'keywords': ['hello', 'world']},
                ...
            ]
        """
        sentences = self.split_into_sentences(text)
        
        results = []
        for sentence in sentences:
            keywords = self.extract_keywords(sentence)
            results.append({
                'sentence': sentence,
                'keywords': keywords
            })
        
        return results


# Testing function
if __name__ == "__main__":
    processor = TextProcessor()
    
    test_text = """
    Artificial intelligence is transforming the world. 
    Machine learning algorithms can process vast amounts of data. 
    The future of technology looks incredibly promising.
    """
    
    result = processor.process_text(test_text)
    
    print("Text Processing Results:")
    print("=" * 50)
    for i, item in enumerate(result, 1):
        print(f"\nScene {i}:")
        print(f"  Sentence: {item['sentence']}")
        print(f"  Keywords: {', '.join(item['keywords'])}")
