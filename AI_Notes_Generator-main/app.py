from flask import Flask, send_from_directory, request, jsonify
from flask_cors import CORS
import os
import re

app = Flask(__name__, static_folder='.', static_url_path='')
CORS(app)  # Enable CORS for API requests

def generate_notes(text):
    """
    Generate concise notes from input text using extractive summarization
    """
    if not text or len(text.strip()) < 50:
        return "Please provide more text (at least 50 characters) to generate meaningful notes."
    
    # Clean the text
    text = re.sub(r'\s+', ' ', text.strip())
    
    # Split into sentences
    sentences = re.split(r'[.!?]+', text)
    sentences = [s.strip() for s in sentences if len(s.strip()) > 20]
    
    if len(sentences) < 3:
        return "The text is too short. Please provide a longer text for better note generation."
    
    # Extract key points (simple extractive summarization)
    # Score sentences based on word frequency and position
    words = re.findall(r'\b\w+\b', text.lower())
    word_freq = {}
    for word in words:
        if len(word) > 3:  # Ignore short words
            word_freq[word] = word_freq.get(word, 0) + 1
    
    # Score sentences
    sentence_scores = {}
    for i, sentence in enumerate(sentences):
        score = 0
        sentence_words = re.findall(r'\b\w+\b', sentence.lower())
        
        # Frequency score
        for word in sentence_words:
            if word in word_freq:
                score += word_freq[word]
        
        # Position bonus (first sentences are often important)
        if i < len(sentences) * 0.3:
            score *= 1.2
        
        # Length bonus (medium-length sentences are often better)
        if 20 < len(sentence) < 150:
            score *= 1.1
        
        sentence_scores[sentence] = score
    
    # Get top sentences (30-40% of original)
    num_notes = max(3, min(len(sentences) // 3, 10))
    top_sentences = sorted(sentence_scores.items(), key=lambda x: x[1], reverse=True)[:num_notes]
    
    # Sort by original order
    top_sentences = sorted(top_sentences, key=lambda x: sentences.index(x[0]))
    
    # Format as notes
    notes = []
    for i, (sentence, score) in enumerate(top_sentences, 1):
        # Clean up sentence
        sentence = sentence.strip()
        if sentence:
            notes.append(f"• {sentence}")
    
    if not notes:
        return "Unable to generate notes. Please try with a longer text."
    
    result = "\n\n".join(notes)
    
    # Add summary at the top
    summary = f"📝 Generated Notes ({len(notes)} key points):\n\n{result}"
    
    return summary

@app.route("/")
def home():
    """Homepage with hero section"""
    return send_from_directory('.', 'home.html')

@app.route("/notes")
def notes():
    """Notes generation page"""
    return send_from_directory('.', 'notes.html')

@app.route("/api/generate", methods=['POST'])
def api_generate():
    """API endpoint to generate notes from text"""
    try:
        data = request.get_json()
        
        if not data or 'text' not in data:
            return jsonify({'error': 'No text provided'}), 400
        
        text = data['text']
        
        if not text or len(text.strip()) < 10:
            return jsonify({'error': 'Text is too short. Please provide at least 10 characters.'}), 400
        
        # Generate notes
        notes = generate_notes(text)
        
        return jsonify({
            'success': True,
            'notes': notes,
            'original_length': len(text),
            'notes_length': len(notes)
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route("/api/health", methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'service': 'AI Notes Generator API'})

if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
