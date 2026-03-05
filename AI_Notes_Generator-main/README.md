# AI Notes Generator

A modern web application for generating concise notes from longer text using AI.

![AI Notes Generator](https://img.shields.io/badge/AI-Notes%20Generator-blue)
![Python](https://img.shields.io/badge/Python-3.7+-green)
![Flask](https://img.shields.io/badge/Flask-3.0-blue)

## Features

- 🎓 **Ideal for Students** - Perfect for summarizing lectures and study materials
- ⏱ **Saves Time** - Quickly generate notes from long documents
- 📄 **Summarizes Documents** - Extract key points from any text

## Project Structure

All files are in the root directory for easy GitHub import:

```
AI_Notes_Generator/
├── index.html          # GitHub Pages entry point (redirects to home.html)
├── home.html           # Homepage with hero section
├── notes.html          # Notes generation page
├── home.css            # Stylesheet
├── hero.png            # Hero illustration (optional)
├── app.py              # Flask application
├── requirements.txt    # Python dependencies
├── .gitignore         # Git ignore file
└── README.md          # This file
```

## Quick Start

### Option 1: Direct HTML (No Server Needed)

Simply open `home.html` in your web browser - it works standalone!

### Option 2: Using Flask

1. **Install dependencies:**
```bash
pip install -r requirements.txt
```

2. **Run the Flask application:**
```bash
python app.py
```

3. **Open your browser:**
```
http://127.0.0.1:5000
```

## GitHub Pages Deployment

To deploy on GitHub Pages:

1. Push all files to your GitHub repository
2. Go to Settings → Pages
3. Select source branch (usually `main` or `master`)
4. Your site will be available at: `https://yourusername.github.io/AI_Notes_Generator/`

**Note:** GitHub Pages serves static files, so `index.html` will automatically redirect to `home.html`.

## Pages

- **Homepage** (`home.html` or `/`) - Hero section with features
- **Notes Generator** (`notes.html` or `/notes`) - Main notes generation interface

## Technologies Used

- HTML5
- CSS3 (with modern gradients and animations)
- JavaScript (localStorage for text persistence)
- Flask (Python web framework)
- Responsive Design (mobile-friendly)

## Features in Detail

### Homepage
- Beautiful hero section with illustration
- Quick input card for immediate text entry
- Feature highlights section
- Smooth navigation to notes page

### Notes Page
- Large text input area
- Generate Notes button with loading state
- Result display area
- Tag system for categorization
- Text persistence between pages

## Development

### Local Development

```bash
# Clone the repository
git clone https://github.com/yourusername/AI_Notes_Generator.git
cd AI_Notes_Generator

# Install dependencies
pip install -r requirements.txt

# Run the app
python app.py
```

## Backend API

The application includes a Flask backend with a RESTful API for note generation.

### API Endpoints

#### POST `/api/generate`
Generate notes from input text.

**Request:**
```json
{
  "text": "Your long text here..."
}
```

**Response:**
```json
{
  "success": true,
  "notes": "📝 Generated Notes (5 key points):\n\n• Point 1\n\n• Point 2...",
  "original_length": 500,
  "notes_length": 200
}
```

#### GET `/api/health`
Health check endpoint.

**Response:**
```json
{
  "status": "healthy",
  "service": "AI Notes Generator API"
}
```

### Testing the API

You can test the API using the included test script:

```bash
# In one terminal, start the Flask server
python app.py

# In another terminal, run the test
python test_api.py
```

Or use curl:
```bash
curl -X POST http://127.0.0.1:5000/api/generate \
  -H "Content-Type: application/json" \
  -d '{"text": "Your text here..."}'
```

## How It Works

The backend uses **extractive summarization** to generate notes:

1. **Text Processing**: Cleans and normalizes the input text
2. **Sentence Extraction**: Splits text into meaningful sentences
3. **Scoring Algorithm**: Scores sentences based on:
   - Word frequency (important keywords)
   - Position (earlier sentences often more important)
   - Length (optimal sentence length)
4. **Note Generation**: Selects top-scoring sentences (30-40% of original)
5. **Formatting**: Formats selected sentences as bullet-point notes

## Next Steps

- [x] Connect Generate button to AI model backend
- [x] Add loading animation during note generation
- [ ] Implement copy & download notes functionality
- [ ] Add user authentication
- [ ] Create dashboard page
- [ ] Add note history/saving feature
- [ ] Integrate advanced AI models (GPT, BERT, etc.)

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is open source and available under the MIT License.

## Author

Created with ❤️ for students and professionals who need quick note generation.

---

**Made with Flask & Modern Web Technologies**
