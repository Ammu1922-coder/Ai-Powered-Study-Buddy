# How to Run Your AI Study Buddy App

## Prerequisites Check

✅ Python 3.8+ installed  
✅ Node.js 16+ installed  
✅ OpenAI API key  
✅ Supabase account and project set up  

## Step 1: Install Backend Dependencies

Open PowerShell in the project folder:

```powershell
cd "C:\Users\ABHINAYA\OneDrive\Desktop\Ai-powered study buddy\backend"
pip install -r requirements.txt
```

**Note**: This may take a few minutes. If it gets stuck, press `Ctrl+C` and try again.

## Step 2: Set Up Environment Variables

1. In the `backend` folder, create a file named `.env`
2. Copy content from `env_template.txt` or create it with:

```
OPENAI_API_KEY=your_key_here
SUPABASE_URL=your_url_here
SUPABASE_KEY=your_key_here
```

3. Fill in your actual credentials (see `SETUP_SUPABASE.md` for help)

## Step 3: Start Backend Server

In PowerShell (backend folder):

```powershell
uvicorn main:app --reload --port 8000
```

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Application startup complete.
```

**Keep this terminal open!**

## Step 4: Install Frontend Dependencies

Open a **NEW** PowerShell window:

```powershell
cd "C:\Users\ABHINAYA\OneDrive\Desktop\Ai-powered study buddy\frontend"
npm install
```

## Step 5: Start Frontend Server

In the same PowerShell (frontend folder):

```powershell
npm run dev
```

You should see:
```
  VITE v5.x.x  ready in xxx ms

  ➜  Local:   http://localhost:5173/
```

## Step 6: Open the App

1. Open your browser
2. Go to: **http://localhost:5173**
3. You should see the chat interface!

## Testing Supabase Connection

1. Send a message in the chat (e.g., "Explain photosynthesis")
2. Check your Supabase dashboard:
   - Go to **Table Editor**
   - Click `study_interactions` table
   - You should see a new row with your chat data!

## Troubleshooting

**Backend won't start:**
- Check `.env` file exists and has correct values
- Make sure port 8000 is not in use
- Verify all packages installed: `pip list`

**Frontend can't connect:**
- Make sure backend is running on port 8000
- Check browser console (F12) for errors
- Verify `API_URL` in `frontend/src/App.jsx` is `http://localhost:8000`

**Supabase errors:**
- Verify table `study_interactions` exists
- Check credentials in `.env` file
- Ensure Supabase project is active

**OpenAI errors:**
- Verify API key is correct
- Check you have credits in OpenAI account

## Stopping the Servers

- Press `Ctrl+C` in each PowerShell window
- Or close the terminal windows
