# Quick Start Guide

## Prerequisites

- Python 3.8+
- Node.js 16+
- OpenAI API key
- Supabase account (free tier works)

## Step-by-Step Setup

### 1. Backend Setup (5 minutes)

```bash
# Navigate to backend
cd backend

# Install Python dependencies
pip install -r requirements.txt

# Create .env file
# Copy the template and fill in your keys
# Windows: copy .env.example .env
# Mac/Linux: cp .env.example .env
```

Edit `.env` with your credentials:
```
OPENAI_API_KEY=sk-...
SUPABASE_URL=https://xxxxx.supabase.co
SUPABASE_KEY=eyJhbGc...
```

### 2. Supabase Database Setup (3 minutes)

1. Go to https://supabase.com and create a project
2. Open SQL Editor
3. Run this SQL:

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

4. Get your credentials:
   - Go to Project Settings > API
   - Copy "Project URL" → `SUPABASE_URL`
   - Copy "anon public" key → `SUPABASE_KEY`

### 3. Start Backend Server

```bash
cd backend
uvicorn main:app --reload --port 8000
```

You should see: `Uvicorn running on http://127.0.0.1:8000`

### 4. Frontend Setup (2 minutes)

Open a new terminal:

```bash
cd frontend
npm install
npm run dev
```

You should see: `Local: http://localhost:5173`

### 5. Test It!

1. Open http://localhost:5173 in your browser
2. Try these queries:
   - "Explain photosynthesis"
   - "Summarize: [paste some notes]"
   - "Generate a quiz on Python basics"

## Troubleshooting

**Backend won't start:**
- Check that all dependencies are installed: `pip install -r requirements.txt`
- Verify your `.env` file has all three keys
- Make sure port 8000 is not in use

**Frontend can't connect:**
- Ensure backend is running on port 8000
- Check browser console for CORS errors
- Verify API_URL in App.jsx matches your backend URL

**Database errors:**
- Verify Supabase table was created correctly
- Check that SUPABASE_URL and SUPABASE_KEY are correct
- Ensure your Supabase project is active

**OpenAI errors:**
- Verify your API key is valid
- Check you have credits in your OpenAI account
- Ensure the key starts with `sk-`

## Next Steps

- Customize the AI prompts in `backend/langgraph_workflow.py`
- Add more intent categories
- Enhance the UI in `frontend/src/App.jsx`
- Add conversation history retrieval
