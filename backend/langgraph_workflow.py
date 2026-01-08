from typing import TypedDict, Literal
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
import os
from dotenv import load_dotenv
from supabase_client import store_interaction, get_supabase_client
import uuid
from datetime import datetime

# Load environment variables first
load_dotenv()

# Initialize OpenAI client
llm = ChatOpenAI(temperature=0.7, model="gpt-4o-mini")

# Define state
class StudyState(TypedDict):
    student_message: str
    intent: Literal["concept_explanation", "notes_summarization", "quiz_generation", None]
    response: str
    conversation_id: str
    needs_clarification: bool
    clarification_question: str


def start_node(state: StudyState) -> StudyState:
    """Receive student message and forward to router"""
    return state


def router_node(state: StudyState) -> StudyState:
    """Classify student intent based on keywords"""
    message = state["student_message"].lower()
    
    # Routing rules
    if any(keyword in message for keyword in ["explain", "what is", "how does", "tell me about", "describe"]):
        intent = "concept_explanation"
    elif any(keyword in message for keyword in ["summarize", "summary", "short notes", "key points", "brief"]):
        intent = "notes_summarization"
    elif any(keyword in message for keyword in ["quiz", "mcq", "flashcard", "practice question", "test me", "questions"]):
        intent = "quiz_generation"
    else:
        intent = None
    
    state["intent"] = intent
    return state


def concept_explanation_node(state: StudyState) -> StudyState:
    """Handle concept explanation requests"""
    message = state["student_message"]
    intent = state["intent"]
    
    # Check if we need clarification
    if not message or len(message.split()) < 3:
        state["needs_clarification"] = True
        state["clarification_question"] = "What concept would you like me to explain? Please provide more details about the topic."
        state["response"] = state["clarification_question"]
        return state
    
    # Generate explanation
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful study buddy. Explain concepts in simple, clear terms that are easy for students to understand. Use examples when helpful."),
        ("user", f"Explain this concept: {message}")
    ])
    
    chain = prompt | llm
    response = chain.invoke({}).content
    
    state["response"] = response
    state["needs_clarification"] = False
    return state


def notes_summarization_node(state: StudyState) -> StudyState:
    """Handle notes summarization requests"""
    message = state["student_message"]
    
    # Check if we need clarification
    if not message or len(message.split()) < 5:
        state["needs_clarification"] = True
        state["clarification_question"] = "What notes or content would you like me to summarize? Please paste the text or describe the topic."
        state["response"] = state["clarification_question"]
        return state
    
    # Generate summary
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful study buddy. Create concise, well-organized summaries with key points and main ideas."),
        ("user", f"Summarize the following notes or content: {message}")
    ])
    
    chain = prompt | llm
    response = chain.invoke({}).content
    
    state["response"] = response
    state["needs_clarification"] = False
    return state


def quiz_generation_node(state: StudyState) -> StudyState:
    """Handle quiz/flashcard generation requests"""
    message = state["student_message"]
    
    # Check if we need clarification
    if not message or len(message.split()) < 3:
        state["needs_clarification"] = True
        state["clarification_question"] = "What topic would you like a quiz or flashcards for? Please specify the subject or topic."
        state["response"] = state["clarification_question"]
        return state
    
    # Generate quiz
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful study buddy. Generate educational quizzes or flashcards with clear questions and answers. Format them in a student-friendly way."),
        ("user", f"Generate a quiz or flashcards for: {message}")
    ])
    
    chain = prompt | llm
    response = chain.invoke({}).content
    
    state["response"] = response
    state["needs_clarification"] = False
    return state


def default_node(state: StudyState) -> StudyState:
    """Handle cases where intent is unclear"""
    state["needs_clarification"] = True
    state["clarification_question"] = "I'm not sure what you need help with. Could you clarify? Are you looking for:\n- An explanation of a concept?\n- A summary of notes?\n- A quiz or flashcards?"
    state["response"] = state["clarification_question"]
    return state


# Build the graph
def build_study_graph():
    workflow = StateGraph(StudyState)
    
    # Add nodes
    workflow.add_node("start", start_node)
    workflow.add_node("router", router_node)
    workflow.add_node("concept_explanation", concept_explanation_node)
    workflow.add_node("notes_summarization", notes_summarization_node)
    workflow.add_node("quiz_generation", quiz_generation_node)
    workflow.add_node("default", default_node)
    
    # Set entry point
    workflow.set_entry_point("start")
    
    # Add edges
    workflow.add_edge("start", "router")
    
    # Conditional routing from router
    def route_intent(state: StudyState) -> str:
        intent = state["intent"]
        if intent == "concept_explanation":
            return "concept_explanation"
        elif intent == "notes_summarization":
            return "notes_summarization"
        elif intent == "quiz_generation":
            return "quiz_generation"
        else:
            return "default"
    
    workflow.add_conditional_edges(
        "router",
        route_intent,
        {
            "concept_explanation": "concept_explanation",
            "notes_summarization": "notes_summarization",
            "quiz_generation": "quiz_generation",
            "default": "default"
        }
    )
    
    # All study nodes go to END
    workflow.add_edge("concept_explanation", END)
    workflow.add_edge("notes_summarization", END)
    workflow.add_edge("quiz_generation", END)
    workflow.add_edge("default", END)
    
    return workflow.compile()


# Global graph instance
study_graph = build_study_graph()


def process_study_query(message: str, conversation_id: str = None) -> dict:
    """Process a study query through the LangGraph workflow"""
    if not conversation_id:
        conversation_id = str(uuid.uuid4())
    
    # Initialize state
    initial_state: StudyState = {
        "student_message": message,
        "intent": None,
        "response": "",
        "conversation_id": conversation_id,
        "needs_clarification": False,
        "clarification_question": ""
    }
    
    # Run the graph
    result = study_graph.invoke(initial_state)
    
    # Store interaction in Supabase
    try:
        store_interaction(
            conversation_id=conversation_id,
            student_query=message,
            intent=result["intent"],
            ai_response=result["response"],
            timestamp=datetime.utcnow().isoformat()
        )
    except Exception as e:
        print(f"Error storing interaction: {e}")
    
    return {
        "response": result["response"],
        "conversation_id": conversation_id,
        "intent": result["intent"]
    }
