# Personality Engine - AI Companion System

A sophisticated system that extracts user memory from chat messages and transforms AI responses based on different personality types.

## Features

### 🧠 Memory Extraction Module
- **User Preferences**: Communication style, topics of interest, work/personal preferences
- **Emotional Patterns**: Dominant emotions, stress indicators, emotional stability assessment
- **Facts Worth Remembering**: Important information extracted from conversations

### 🎭 Personality Engine
Transforms agent responses into different personality styles:
- **Calm Mentor**: Supportive, educational, and encouraging
- **Witty Friend**: Casual, friendly, and lighthearted
- **Therapist**: Reflective, empathetic, and exploratory

### 📊 Demo Interface
Interactive web interface showing:
- Before/after personality transformations
- Extracted memory visualization
- Side-by-side comparison of all personality types

## Project Structure

```
personlity engine/
├── app.py                 # Flask web application
├── memory_extractor.py    # Memory extraction module
├── personality_engine.py  # Personality transformation engine
├── templates/
│   └── index.html        # Web interface
├── requirements.txt      # Python dependencies
├── README.md            # This file
└── Dockerfile           # Docker configuration (optional)
```

## Quick Start

### Step 1: Create Virtual Environment (Recommended)
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```
*Note: On macOS, use `pip3` if `pip` is not available, or use the virtual environment as shown above.*

Or use the startup script (creates venv automatically):
```bash
./start.sh
```

### Step 3: Run the Application
```bash
python app.py
```

### Step 4: Open in Browser
Navigate to: **http://localhost:5001**

### What You'll See
1. **Sample Messages Loaded**: 30 sample chat messages are pre-loaded
2. **Base Response**: A default response is ready to transform
3. **Click "Run Full Demo"**: See memory extraction and personality transformations

### Testing the System
Run the test script to verify everything works:
```bash
python test_system.py
```

## Usage

### 1. Input Chat Messages
- Click "Load Sample Messages" to load 30 sample messages
- Or paste your own messages in JSON format:
```json
[
  {"role": "user", "content": "Your message here"},
  ...
]
```

### 2. Extract Memory
- Click "Extract Memory" to analyze the messages
- View extracted preferences, emotional patterns, and facts

### 3. Transform Responses
- Enter a base response in the text area
- Click "Run Full Demo" to see transformations
- Compare original vs. personality-transformed responses

## Example: Before/After Personality Transformations

### Input
**Base Response:**
> "You have a lot on your plate right now. Here are some strategies to manage your workload: prioritize tasks, break them into smaller chunks, and take regular breaks."

**User Memory Context:**
- Emotional State: Stressed, needs support
- Preferences: Casual communication, technology interests
- Stress Indicators: "stressed", "overwhelmed", "deadline"

### Output Transformations

#### 📄 Original (Default)
> "You have a lot on your plate right now. Here are some strategies to manage your workload: prioritize tasks, break them into smaller chunks, and take regular breaks."

#### 🧘 Calm Mentor
> "Let me help you with that. You have a lot on your plate right now. Here's a helpful approach: prioritize tasks, break them into smaller chunks, and take regular breaks. Remember, you've got this, and I'm here to support you."

**Changes:**
- Added supportive opening: "Let me help you with that"
- Structured the response with "Here's a helpful approach"
- Added encouraging ending based on detected stress

#### 😄 Witty Friend
> "Hey! You have a lot on your plate right now (just saying!). Here are some strategies to manage your workload: prioritize tasks, break them into smaller chunks, and take regular breaks."

**Changes:**
- Casual greeting: "Hey!"
- Friendly interjection: "(just saying!)"
- More conversational tone throughout

#### 💭 Therapist
> "That sounds challenging, and it's completely understandable to feel that way. It sounds like you have a lot on your plate right now. Here are some strategies to manage your workload: prioritize tasks, break them into smaller chunks, and take regular breaks. What's your experience with that?"

**Changes:**
- Validation: "That sounds challenging, and it's completely understandable"
- Reflective language: "It sounds like..."
- Open-ended question: "What's your experience with that?"
- Empathetic acknowledgment of stress

## API Endpoints

### `POST /api/extract-memory`
Extract memory from chat messages.

**Request:**
```json
{
  "messages": [
    {"role": "user", "content": "..."}
  ]
}
```

**Response:**
```json
{
  "success": true,
  "memory": {
    "preferences": {...},
    "emotional_patterns": {...},
    "facts": [...]
  }
}
```

### `POST /api/transform-response`
Transform a response based on personality type.

**Request:**
```json
{
  "base_response": "Your response here",
  "personality": "calm_mentor",
  "user_memory": {...}
}
```

**Response:**
```json
{
  "success": true,
  "original": "...",
  "transformed": "...",
  "personality": "calm_mentor",
  "personality_description": "..."
}
```

### `POST /api/demo`
Complete demo: extract memory and show all transformations.

**Request:**
```json
{
  "messages": [...],
  "base_response": "..."
}
```

### `GET /api/sample-messages`
Get 30 sample chat messages for testing.

## Deployment

### Option 1: Vercel (Recommended)

1. **Push to GitHub**:
```bash
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/YOUR_USERNAME/REPO_NAME.git
git branch -M main
git push -u origin main
```

2. **Deploy on Vercel**:
   - Go to [vercel.com](https://vercel.com) and sign up/login
   - Click "Add New Project" → Import your GitHub repository
   - Vercel auto-detects Python - click "Deploy"
   - Your app will be live at `https://your-project.vercel.app`

**Note**: No environment variables needed. Vercel automatically sets `PORT`.

### Option 2: Heroku

1. **Install Heroku CLI** and login

2. **Deploy**:
```bash
heroku create your-app-name
git push heroku main
```

### Option 3: Docker

1. **Build the image**:
```bash
docker build -t personality-engine .
```

2. **Run the container**:
```bash
docker run -p 5001:5001 personality-engine
```

### Option 4: Local Production

For production locally, use gunicorn:
```bash
gunicorn --bind 0.0.0.0:$PORT app:app
```

## Troubleshooting

**Port already in use?**
- Change the port in `app.py` or set `PORT` environment variable

**Module not found?**
- Make sure you've activated the virtual environment: `source venv/bin/activate`
- Make sure you've run `pip install -r requirements.txt`
- Check you're using Python 3.8+
- On macOS, use `python3` and `pip3` if `python`/`pip` don't work

**Import errors?**
- Ensure you're in the project directory
- Check all files are present

## Architecture & Design

For detailed architecture documentation, see [ARCHITECTURE.md](ARCHITECTURE.md).

### Key Design Decisions
- **Rule-based memory extraction**: Uses keyword matching and pattern detection
- **Modular personality system**: Each personality is a separate transformation function
- **Structured output**: Memory stored in dataclasses for type safety
- **Separation of concerns**: Memory extraction and personality transformation are separate modules

## Future Enhancements

- [ ] Integration with LLM APIs for more sophisticated extraction
- [ ] Machine learning models for emotion detection
- [ ] More personality types
- [ ] User memory persistence (database)
- [ ] Real-time chat interface
- [ ] Personality blending (mix multiple personalities)

## License

MIT License - feel free to use and modify as needed.

## Author

Built as a demonstration of:
- Reasoning and prompt design
- Structured output parsing
- Working with user memory (core in companion AI)
- Ability to design modular systems

