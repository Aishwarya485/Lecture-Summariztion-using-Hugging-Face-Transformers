import streamlit as st
import os
from typing import TypedDict, Annotated
import operator
import time

# LangGraph & LangChain imports
from langgraph.graph import StateGraph, END
from langchain_groq import ChatGroq
from tavily import TavilyClient

# --- 1. PAGE CONFIGURATION ---
st.set_page_config(
    page_title="AI Research Assistant", 
    page_icon="🤖", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- 2. ENHANCED CUSTOM CSS ---
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700;800&display=swap');
    
    * {
        font-family: 'Poppins', sans-serif;
    }
    
    /* Main background with animated gradient */
    .main {
        background: linear-gradient(-45deg, #667eea, #764ba2, #f093fb, #4facfe);
        background-size: 400% 400%;
        animation: gradientShift 15s ease infinite;
    }
    
    @keyframes gradientShift {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    
    .stApp {
        background: transparent;
    }
    
    /* Hero Section */
    .hero-section {
        text-align: center;
        padding: 3rem 2rem;
        margin-bottom: 2rem;
        background: rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(10px);
        border-radius: 25px;
        box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.37);
        border: 1px solid rgba(255, 255, 255, 0.18);
        animation: fadeInDown 0.8s ease-out;
    }
    
    @keyframes fadeInDown {
        from {
            opacity: 0;
            transform: translateY(-30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    .hero-title {
        font-size: 4rem !important;
        font-weight: 800 !important;
        background: linear-gradient(135deg, #ffffff 0%, #e0e7ff 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 1rem !important;
        text-shadow: 2px 2px 20px rgba(0,0,0,0.3);
        animation: titleFloat 3s ease-in-out infinite;
    }
    
    @keyframes titleFloat {
        0%, 100% { transform: translateY(0px); }
        50% { transform: translateY(-10px); }
    }
    
    .hero-subtitle {
        color: #ffffff;
        font-size: 1.3rem;
        font-weight: 300;
        letter-spacing: 1px;
        opacity: 0.9;
    }
    
    .hero-emoji {
        font-size: 5rem;
        display: inline-block;
        animation: rotate 4s linear infinite;
        margin-bottom: 1rem;
    }
    
    @keyframes rotate {
        from { transform: rotate(0deg); }
        to { transform: rotate(360deg); }
    }
    
    /* Glass card effect */
    .glass-card {
        background: rgba(255, 255, 255, 0.95);
        border-radius: 20px;
        padding: 2rem;
        margin: 1rem 0;
        box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.2);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.5);
        animation: fadeIn 0.6s ease-out;
    }
    
    @keyframes fadeIn {
        from { opacity: 0; transform: scale(0.95); }
        to { opacity: 1; transform: scale(1); }
    }
    
    /* Input styling */
    .stTextInput > div > div > input {
        background: white;
        border-radius: 20px;
        border: 3px solid #a78bfa;
        padding: 20px;
        font-size: 1.15rem;
        box-shadow: 0 4px 15px rgba(167, 139, 250, 0.3);
        transition: all 0.3s ease;
    }
    
    .stTextInput > div > div > input:focus {
        border-color: #f093fb;
        box-shadow: 0 6px 25px rgba(240, 147, 251, 0.5);
        transform: translateY(-2px);
    }
    
    /* Button with gradient and animation */
    .stButton > button {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        color: white;
        font-size: 1.3rem;
        font-weight: 700;
        border: none;
        border-radius: 20px;
        padding: 18px 50px;
        box-shadow: 0 6px 25px rgba(245, 87, 108, 0.4);
        transition: all 0.3s ease;
        width: 100%;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    .stButton > button:hover {
        transform: translateY(-3px) scale(1.02);
        box-shadow: 0 8px 30px rgba(245, 87, 108, 0.6);
        background: linear-gradient(135deg, #f5576c 0%, #f093fb 100%);
    }
    
    .stButton > button:active {
        transform: translateY(-1px);
    }
    
    /* Sidebar styling */
    section[data-testid="stSidebar"] {
        background: #7B68EE !important;
    }
    
    section[data-testid="stSidebar"] * {
        color: white !important;
    }
    
    section[data-testid="stSidebar"] .stTextInput > label {
        color: white !important;
        font-weight: 600 !important;
        font-size: 1rem !important;
    }
    
    section[data-testid="stSidebar"] .stTextInput > div > div > input {
        background: white !important;
        color: black !important;
        border: none !important;
        border-radius: 15px !important;
        padding: 15px !important;
        box-shadow: 0 2px 8px rgba(0,0,0,0.2) !important;
    }
    
    section[data-testid="stSidebar"] .stButton > button {
        background: rgba(255, 255, 255, 0.2);
        border: 1px solid rgba(255, 255, 255, 0.3);
        font-size: 0.9rem;
        padding: 10px 15px;
    }
    
    section[data-testid="stSidebar"] .stButton > button:hover {
        background: rgba(255, 255, 255, 0.3);
        transform: translateX(5px);
    }
    
    /* Metrics with modern cards */
    [data-testid="stMetricValue"] {
        font-size: 2.5rem;
        font-weight: 800;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    
    [data-testid="stMetric"] {
        background: linear-gradient(135deg, #f6f8fb 0%, #ffffff 100%);
        padding: 1.5rem;
        border-radius: 15px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.08);
        border: 2px solid #e0e7ff;
    }
    
    /* Status box */
    .stStatus {
        background: white;
        border-radius: 20px;
        box-shadow: 0 8px 25px rgba(0,0,0,0.1);
        border: 2px solid #a78bfa;
    }
    
    /* Expander */
    .streamlit-expanderHeader {
        background: linear-gradient(135deg, #f3f4f6 0%, #e5e7eb 100%);
        border-radius: 15px;
        font-weight: 600;
        padding: 1rem;
        border: 2px solid #d1d5db;
    }
    
    /* Custom scrollbar */
    ::-webkit-scrollbar {
        width: 10px;
        height: 10px;
    }
    
    ::-webkit-scrollbar-track {
        background: rgba(255,255,255,0.1);
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 10px;
    }
    
    /* Divider */
    hr {
        margin: 2.5rem 0;
        border: none;
        height: 3px;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.8), transparent);
    }
    
    /* Answer section */
    .answer-section {
        background: white;
        border-radius: 20px;
        padding: 2rem;
        box-shadow: 0 8px 25px rgba(0,0,0,0.1);
        border-left: 5px solid #667eea;
        animation: slideInUp 0.5s ease-out;
    }
    
    @keyframes slideInUp {
        from {
            opacity: 0;
            transform: translateY(30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    /* Pulse animation for important elements */
    .pulse {
        animation: pulse 2s ease-in-out infinite;
    }
    
    @keyframes pulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.7; }
    }
</style>
""", unsafe_allow_html=True)

# --- 3. HERO SECTION ---
st.markdown("""
<div class="hero-section">
    <div class="hero-emoji">🤖</div>
    <h1 class="hero-title">AI Research Assistant</h1>
    <p class="hero-subtitle">⚡ Powered by LangGraph • Groq • Tavily</p>
</div>
""", unsafe_allow_html=True)

# --- 4. SIDEBAR CONFIGURATION ---
with st.sidebar:
    st.markdown("## ⚙️ Configuration")
    st.markdown("---")
    
    st.markdown("### 🔑 Groq API Key")
    groq_key = st.text_input("Groq API Key", type="password", help="Get your key from console.groq.com", label_visibility="collapsed")
    
    st.markdown("### 🔑 Tavily API Key")
    tavily_key = st.text_input("Tavily API Key", type="password", help="Get your key from tavily.com", label_visibility="collapsed")
    
    st.markdown("---")
    st.markdown("### 🧠 Model Information")
    st.info("**Model:** Llama-3.3-70B Versatile\n\n**Temperature:** 0.9\n\n**Purpose:** Balanced creativity & accuracy")
    
    st.markdown("---")
    st.markdown("### 💡 Quick Examples")
    
    examples = [
        "🚀 Latest AI developments Dec 2024",
        "💡 What is quantum computing?",
        "🐍 Best practices for Python async",
        "🌱 Current state of renewable energy",
        "🤖 Explain transformer architecture",
        "📊 Stock market trends today",
        "🎨 How does DALL-E work?",
        "⚛️ Explain nuclear fusion"
    ]
    
    for ex in examples:
        if st.button(ex, key=ex, use_container_width=True):
            st.session_state.query = ex.split(" ", 1)[1]
            st.rerun()
    
    st.markdown("---")
    st.markdown("### 🔄 Workflow")
    st.markdown("""
    **Step 1:** 🧠 Analyze Query  
    **Step 2:** 🔀 Smart Routing  
    **Step 3:** 🌐 Web Search (if needed)  
    **Step 4:** ✍️ Synthesize Answer  
    """)
    
    if not groq_key or not tavily_key:
        st.warning("⚠️ Please enter both API keys to continue")

# --- 5. CORE LOGIC ---
class ResearchState(TypedDict):
    query: str
    needs_search: bool
    search_results: str
    final_answer: str
    steps: Annotated[list[str], operator.add]

@st.cache_resource
def get_graph(groq_api_key, tavily_api_key):
    llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0.9, groq_api_key=groq_api_key)
    tavily_client = TavilyClient(api_key=tavily_api_key)

    def analyze_query(state: ResearchState):
        prompt = f"""Analyze if this query needs web search or direct answer: {state['query']}
        
Respond with only 'SEARCH' or 'DIRECT'.
- SEARCH: Recent info, current events, specific data
- DIRECT: General knowledge, concepts, explanations"""
        response = llm.invoke(prompt)
        needs_search = "SEARCH" in response.content.upper()
        return {
            "needs_search": needs_search, 
            "steps": [f"🧠 **Analysis** → {'Web Search Required' if needs_search else 'Direct Knowledge Available'}"]
        }

    def search_web(state: ResearchState):
        search_response = tavily_client.search(query=state["query"], max_results=3)
        results = "\n\n".join([f"**Source:** {r['url']}\n{r['content']}" for r in search_response['results']])
        return {
            "search_results": results, 
            "steps": [f"🌐 **Search** → Retrieved {len(search_response['results'])} relevant sources"]
        }

    def synthesize_answer(state: ResearchState):
        prompt = f"""Based on these search results, provide a comprehensive answer:

Search Results:
{state['search_results']}

Query: {state['query']}

Provide a well-structured, informative answer with key insights."""
        response = llm.invoke(prompt)
        return {
            "final_answer": response.content, 
            "steps": ["✍️ **Synthesis** → Generated comprehensive answer"]
        }

    def direct_answer(state: ResearchState):
        prompt = f"Provide a clear, detailed answer to: {state['query']}"
        response = llm.invoke(prompt)
        return {
            "final_answer": response.content, 
            "steps": ["💡 **Direct** → Retrieved from knowledge base"]
        }

    def route_query(state: ResearchState):
        return "search" if state["needs_search"] else "direct"

    workflow = StateGraph(ResearchState)
    workflow.add_node("analyze", analyze_query)
    workflow.add_node("search", search_web)
    workflow.add_node("synthesize", synthesize_answer)
    workflow.add_node("direct", direct_answer)
    
    workflow.set_entry_point("analyze")
    workflow.add_conditional_edges("analyze", route_query, {"search": "search", "direct": "direct"})
    workflow.add_edge("search", "synthesize")
    workflow.add_edge("synthesize", END)
    workflow.add_edge("direct", END)
    
    return workflow.compile()

# --- 6. MAIN INTERFACE ---
col1, col2, col3 = st.columns([1, 8, 1])
with col2:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    
    query = st.text_input(
        "🔍 Enter your research question",
        placeholder="e.g., What are the latest breakthroughs in AI from December 2024?",
        value=st.session_state.get('query', ''),
        label_visibility="collapsed"
    )
    
    col_btn1, col_btn2, col_btn3 = st.columns([2, 4, 2])
    with col_btn2:
        run_button = st.button("🚀 Start Research", use_container_width=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

# --- 7. PROCESSING & RESULTS ---
if run_button and groq_key and tavily_key and query:
    col1, col2, col3 = st.columns([1, 8, 1])
    with col2:
        with st.status("🔄 Agent is working on your request...", expanded=True) as status:
            app = get_graph(groq_key, tavily_key)
            
            initial_input = {
                "query": query,
                "needs_search": False,
                "search_results": "",
                "final_answer": "",
                "steps": []
            }
            
            result = app.invoke(initial_input)
            
            for step in result["steps"]:
                st.markdown(step)
                time.sleep(0.4)
            
            status.update(label="✅ Research Complete!", state="complete", expanded=False)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Metrics with icons
        metric_col1, metric_col2, metric_col3 = st.columns(3)
        with metric_col1:
            st.metric("🔍 Web Search", "Yes ✓" if result["needs_search"] else "No ✗")
        with metric_col2:
            st.metric("⚡ Processing Steps", len(result["steps"]))
        with metric_col3:
            sources = len(result["search_results"].split("**Source:**")) - 1 if result["search_results"] else 0
            st.metric("📚 Sources Used", sources)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Answer section with animation
        st.markdown('<div class="answer-section">', unsafe_allow_html=True)
        st.markdown("### 💬 Final Answer")
        st.markdown(result["final_answer"])
        st.markdown('</div>', unsafe_allow_html=True)
        
        if result["search_results"]:
            with st.expander("📖 View Detailed Source Information"):
                st.markdown(result["search_results"])

elif run_button and query and (not groq_key or not tavily_key):
    col1, col2, col3 = st.columns([1, 8, 1])
    with col2:
        st.error("❌ Please provide both API keys in the sidebar configuration!")
elif run_button and not query:
    col1, col2, col3 = st.columns([1, 8, 1])
    with col2:
        st.warning("⚠️ Please enter a research question first!")

# --- 8. FOOTER ---
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("---")
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    st.markdown(
        '<p style="text-align: center; color: white; font-size: 1rem; font-weight: 300;">Made with ❤️ using LangGraph | © 2024</p>',
        unsafe_allow_html=True
    )