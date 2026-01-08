# AI-Powered Study Buddy

A minimal AI-powered Study Buddy that helps students learn through natural language interactions. The system can explain concepts, summarize notes, and generate quizzes or flashcards.

## Features

- **Natural Language Queries**: Ask questions in plain English
- **Intent Recognition**: Automatically identifies what type of help you need
- **Concept Explanations**: Get simple, clear explanations of complex topics
- **Notes Summarization**: Summarize long notes into key points
- **Quiz Generation**: Generate practice questions and flashcards
- **Clarification Questions**: The AI asks for more details when needed
- **Conversation History**: All interactions are stored in Supabase

## Tech Stack

- **Frontend**: React with Vite
- **Backend**: Python FastAPI
- **AI Workflow**: LangGraph for conversational flow
- **Database**: Supabase (PostgreSQL)
- **AI Model**: OpenAI GPT-4o-mini

## Project Structure

```
.
├── backend/
│   ├── main.py                 # FastAPI application
│   ├── langgraph_workflow.py   # LangGraph conversation workflow
│   ├── supabase_client.py      # Supabase database client
│   ├── requirements.txt        # Python dependencies
│   └── README.md              # Backend setup instructions
├── frontend/
│   ├── src/
│   │   ├── App.jsx             # Main React component
│   │   ├── App.css             # Styles
│   │   ├── main.jsx            # React entry point
│   │   └── index.css           # Global styles
│   ├── package.json            # Node dependencies
│   └── vite.config.js          # Vite configuration
└── README.md                   # This file
```

## Setup Instructions

### 1. Backend Setup

```bash
cd backend
pip install -r requirements.txt
```

Create a `.env` file in the `backend` directory:

```
OPENAI_API_KEY=your_openai_api_key_here
SUPABASE_URL=your_supabase_url_here
SUPABASE_KEY=your_supabase_key_here
```

Run the backend server:

```bash
uvicorn main:app --reload --port 8000
```

### 2. Supabase Setup

1. Create a new Supabase project at https://supabase.com
2. Go to SQL Editor and run:

```sql
CREATE TABLE study_interactions (
    id BIGSERIAL PRIMARY KEY,
    conversation_id TEXT NOT NULL,
    student_query TEXT NOT NULL,
    intent TEXT,
    ai_response TEXT NOT NULL,
    timestamp TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
```

3. Get your Supabase URL and API key from Project Settings > API
4. Add them to your `.env` file

### 3. Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

The frontend will run on `http://localhost:5173`

## Usage

1. Start the backend server (port 8000)
2. Start the frontend dev server (port 5173)
3. Open your browser to `http://localhost:5173`
4. Start chatting with your AI Study Buddy!

### Example Queries

- **Concept Explanation**: "Explain photosynthesis" or "What is quantum computing?"
- **Notes Summarization**: "Summarize these notes: [paste your notes]"
- **Quiz Generation**: "Generate a quiz on Python programming" or "Create flashcards for biology chapter 5"

## API Endpoints

### POST /chat

Send a study query to the AI.

**Request:**
```json
{
  "message": "Explain photosynthesis",
  "conversation_id": "optional-uuid"
}
```

**Response:**
```json
{
  "response": "Photosynthesis is the process...",
  "conversation_id": "uuid",
  "intent": "concept_explanation"
}
```

## Intent Classification

The system automatically classifies queries into:

- `concept_explanation`: For "explain", "what is", "how does" queries
- `notes_summarization`: For "summarize", "key points" queries
- `quiz_generation`: For "quiz", "flashcards", "practice questions" queries

## License

MIT
