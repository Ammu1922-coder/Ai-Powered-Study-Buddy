# Supabase Setup Guide

## Step 1: Create Supabase Account & Project

1. Go to https://supabase.com
2. Sign up or log in
3. Click "New Project"
4. Fill in:
   - **Name**: AI Study Buddy (or any name)
   - **Database Password**: Create a strong password (save it!)
   - **Region**: Choose closest to you
5. Click "Create new project" (takes 1-2 minutes)

## Step 2: Get Your Supabase Credentials

1. In your Supabase project dashboard, click **Settings** (gear icon) in the left sidebar
2. Click **API** in the settings menu
3. Copy these values:
   - **Project URL** → This is your `SUPABASE_URL`
   - **anon public** key → This is your `SUPABASE_KEY`

## Step 3: Create the Database Table

1. In Supabase dashboard, click **SQL Editor** in the left sidebar
2. Click **New query**
3. Paste this SQL:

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

4. Click **Run** (or press Ctrl+Enter)
5. You should see "Success. No rows returned"

## Step 4: Verify Table Creation

1. Click **Table Editor** in the left sidebar
2. You should see `study_interactions` table
3. Click on it to see the columns

## Step 5: Add Credentials to .env File

1. In `backend` folder, create a file named `.env`
2. Copy the content from `env_template.txt`
3. Fill in your credentials:

```
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxx
SUPABASE_URL=https://xxxxxxxxxxxxx.supabase.co
SUPABASE_KEY=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.xxxxxxxxxxxxx
```

**Important**: Make sure there are NO quotes around the values!

## Done! ✅

Your Supabase is now connected. The app will automatically store all chat interactions in this table.
