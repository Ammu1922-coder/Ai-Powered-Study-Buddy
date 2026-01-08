# AI Study Buddy - Backend

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Create a `.env` file with your credentials:
```
OPENAI_API_KEY=your_openai_api_key_here
SUPABASE_URL=your_supabase_url_here
SUPABASE_KEY=your_supabase_key_here
```

3. Run the server:
```bash
uvicorn main:app --reload --port 8000
```

## Supabase Setup

Create a table named `study_interactions` with the following schema:

```sql
CREATE TABLE study_interactions (
    id BIGSERIAL PRIMARY KEY,
    conversation_id TEXT NOT NULL,
    student_query TEXT NOT NULL,
    intent TEXT,
    ai_response TEXT NOT NULL,
    timestamp TIMESTAMPTZ NOT NULL
);
```

## API Endpoints

- `POST /chat` - Send a study query and get AI response
  - Body: `{"message": "your question", "conversation_id": "optional"}`
  - Response: `{"response": "AI response", "conversation_id": "uuid", "intent": "intent_type"}`
