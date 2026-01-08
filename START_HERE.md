# 🚀 Quick Start - Run Your AI Study Buddy

## ⚡ Fast Setup (5 minutes)

### 1️⃣ Install Backend Dependencies

Open PowerShell in the **backend** folder:

```powershell
cd backend
pip install -r requirements.txt
```

**If pip gets stuck:** Press `Ctrl+C` to stop, then try again.

### 2️⃣ Set Up Supabase

**A. Create Supabase Account & Project:**
- Go to https://supabase.com and sign up
- Create a new project (takes 1-2 minutes)

**B. Get Your Credentials:**
- In Supabase dashboard → **Settings** → **API**
- Copy **Project URL** and **anon public** key

**C. Create Database Table:**
- Go to **SQL Editor** → **New query**
- Paste and run:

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

**D. Create `.env` File:**
- In `backend` folder, create file named `.env`
- Add your credentials:

```
OPENAI_API_KEY=sk-your-key-here
SUPABASE_URL=https://xxxxx.supabase.co
SUPABASE_KEY=eyJhbGc-your-key-here
```

> 📝 **Need help?** See `SETUP_SUPABASE.md` for detailed instructions

### 3️⃣ Start Backend Server

In PowerShell (backend folder):

```powershell
uvicorn main:app --reload --port 8000
```

✅ You should see: `Uvicorn running on http://127.0.0.1:8000`

**Keep this window open!**

### 4️⃣ Start Frontend Server

Open a **NEW** PowerShell window:

```powershell
cd frontend
npm install
npm run dev
```

✅ You should see: `Local: http://localhost:5173`

### 5️⃣ Open Your App! 🎉

1. Open browser → **http://localhost:5173**
2. Start chatting with your AI Study Buddy!

**Test it:**
- "Explain photosynthesis"
- "Generate a quiz on Python"
- "Summarize: [paste notes]"

### ✅ Verify Supabase Connection

After sending a message:
1. Go to Supabase dashboard → **Table Editor**
2. Click `study_interactions` table
3. You should see your chat data stored! 🎊

---

## 🆘 Troubleshooting

**Backend errors?**
- Check `.env` file exists and has correct values
- Make sure port 8000 is free
- Verify: `pip list` shows all packages

**Frontend can't connect?**
- Ensure backend is running on port 8000
- Check browser console (F12) for errors

**Supabase errors?**
- Verify table exists in Supabase
- Check credentials in `.env` file

---

## 📚 More Help

- **Detailed Supabase setup:** `SETUP_SUPABASE.md`
- **Full run instructions:** `RUN_APP.md`
- **Project overview:** `README.md`
