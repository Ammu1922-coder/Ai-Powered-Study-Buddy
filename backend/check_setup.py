"""
Quick setup checker - Run this to verify your environment is configured correctly
"""
import os
from dotenv import load_dotenv

load_dotenv()

def check_setup():
    print("🔍 Checking your setup...\n")
    
    # Check .env file exists
    if not os.path.exists('.env'):
        print("❌ .env file not found!")
        print("   Create a .env file in the backend folder with:")
        print("   OPENAI_API_KEY=your_key")
        print("   SUPABASE_URL=your_url")
        print("   SUPABASE_KEY=your_key")
        return False
    
    print("✅ .env file found")
    
    # Check environment variables
    openai_key = os.getenv("OPENAI_API_KEY")
    supabase_url = os.getenv("SUPABASE_URL")
    supabase_key = os.getenv("SUPABASE_KEY")
    
    if not openai_key or openai_key == "your_openai_api_key_here":
        print("❌ OPENAI_API_KEY not set or using placeholder")
    else:
        print(f"✅ OPENAI_API_KEY found (starts with: {openai_key[:7]}...)")
    
    if not supabase_url or supabase_url == "your_supabase_url_here":
        print("❌ SUPABASE_URL not set or using placeholder")
    else:
        print(f"✅ SUPABASE_URL found: {supabase_url[:30]}...")
    
    if not supabase_key or supabase_key == "your_supabase_key_here":
        print("❌ SUPABASE_KEY not set or using placeholder")
    else:
        print(f"✅ SUPABASE_KEY found (starts with: {supabase_key[:20]}...)")
    
    # Check if all are set
    if all([openai_key, supabase_url, supabase_key]) and \
       "your_" not in openai_key and "your_" not in supabase_url:
        print("\n🎉 All environment variables are set!")
        
        # Try to import supabase
        try:
            from supabase import create_client
            client = create_client(supabase_url, supabase_key)
            print("✅ Supabase client created successfully")
            
            # Try to query the table
            try:
                result = client.table("study_interactions").select("id").limit(1).execute()
                print("✅ Supabase table 'study_interactions' exists and is accessible!")
            except Exception as e:
                if "relation" in str(e).lower() or "does not exist" in str(e).lower():
                    print("❌ Table 'study_interactions' not found!")
                    print("   Run this SQL in Supabase SQL Editor:")
                    print("   CREATE TABLE study_interactions (")
                    print("       id BIGSERIAL PRIMARY KEY,")
                    print("       conversation_id TEXT NOT NULL,")
                    print("       student_query TEXT NOT NULL,")
                    print("       intent TEXT,")
                    print("       ai_response TEXT NOT NULL,")
                    print("       timestamp TIMESTAMPTZ NOT NULL DEFAULT NOW()")
                    print("   );")
                else:
                    print(f"⚠️  Could not verify table: {e}")
        except ImportError:
            print("❌ Supabase package not installed. Run: pip install supabase")
        except Exception as e:
            print(f"⚠️  Error connecting to Supabase: {e}")
        
        return True
    else:
        print("\n❌ Please fill in all environment variables in .env file")
        return False

if __name__ == "__main__":
    check_setup()
