from supabase import create_client, Client
import os
from typing import Optional

# Initialize Supabase client
supabase: Optional[Client] = None


def get_supabase_client() -> Client:
    """Get or create Supabase client"""
    global supabase
    if supabase is None:
        url = os.getenv("SUPABASE_URL")
        key = os.getenv("SUPABASE_KEY")
        
        if not url or not key:
            raise ValueError("SUPABASE_URL and SUPABASE_KEY must be set in environment variables")
        
        supabase = create_client(url, key)
    return supabase


def store_interaction(
    conversation_id: str,
    student_query: str,
    intent: Optional[str],
    ai_response: str,
    timestamp: str
):
    """Store study interaction in Supabase"""
    client = get_supabase_client()
    
    try:
        result = client.table("study_interactions").insert({
            "conversation_id": conversation_id,
            "student_query": student_query,
            "intent": intent,
            "ai_response": ai_response,
            "timestamp": timestamp
        }).execute()
        return result
    except Exception as e:
        print(f"Error inserting into Supabase: {e}")
        raise
