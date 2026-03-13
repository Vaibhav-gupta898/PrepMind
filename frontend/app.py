import streamlit as st
import requests
import os

# Backend URL
BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8000")

st.set_page_config(page_title="AI Interview Prep Assistant", layout="wide")

st.title("🎓 AI Interview Preparation Assistant")
st.markdown("Prepare for technical interviews with AI-powered semantic search and explanations.")

# Sidebar for filters
st.sidebar.header("🔍 Filters")
try:
    topics_response = requests.get(f"{BACKEND_URL}/topics", timeout=5)
    topics = topics_response.json()["topics"] if topics_response.status_code == 200 else []
except:
    topics = []

try:
    difficulties_response = requests.get(f"{BACKEND_URL}/difficulties", timeout=5)
    difficulties = difficulties_response.json()["difficulties"] if difficulties_response.status_code == 200 else []
except:
    difficulties = []

topic = st.sidebar.selectbox("Select Topic", ["All"] + topics if topics else ["All"])
difficulty = st.sidebar.selectbox("Select Difficulty", ["All"] + difficulties if difficulties else ["All"])

# Display available topics and difficulties
st.sidebar.markdown("---")
st.sidebar.markdown("### Available Topics")
for t in topics:
    st.sidebar.caption(f"• {t}")

# Main query input
st.markdown("### Enter your interview topic or natural language query")
query = st.text_input("", placeholder="e.g., Data structures interview questions about trees, sorting algorithms, OS concurrency")

col1, col2 = st.columns([1, 4])
with col1:
    search_button = st.button("🔍 Search", use_container_width=True)

if search_button:
    if query:
        # Prepare request
        payload = {"query": query, "top_k": 5}
        if topic != "All":
            payload["topic"] = topic
        if difficulty != "All":
            payload["difficulty"] = difficulty

        with st.spinner("Searching and generating explanations..."):
            try:
                response = requests.post(f"{BACKEND_URL}/search", json=payload, timeout=30)
                if response.status_code == 200:
                    results = response.json()
                    if results:
                        st.success(f"✅ Found {len(results)} relevant questions!")
                        for i, q in enumerate(results, 1):
                            with st.container(border=True):
                                col1, col2 = st.columns([3, 1])
                                with col1:
                                    st.subheader(f"{i}. {q['question']}")
                                with col2:
                                    similarity_score = q.get('similarity', 0)
                                    st.metric("Relevance", f"{similarity_score:.2%}")
                                
                                col1, col2 = st.columns(2)
                                with col1:
                                    st.write(f"**Topic:** {q['topic']}")
                                with col2:
                                    st.write(f"**Difficulty:** {q['difficulty']}")
                                
                                with st.expander("📝 Answer"):
                                    st.write(q['answer'])
                                
                                with st.expander("💡 AI Explanation"):
                                    st.write(q['explanation'])
                    else:
                        st.warning("⚠️ No questions found matching your query. Try a different search term!")
                else:
                    st.error(f"❌ Error: {response.text}")
            except requests.exceptions.Timeout:
                st.error("⏱️ Request timed out. Make sure the backend is running and accessible.")
            except requests.exceptions.ConnectionError:
                st.error("❌ Cannot connect to backend. Make sure the server is running on " + BACKEND_URL)
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")
    else:
        st.warning("Please enter a query to search.")

st.markdown("---")
st.markdown("""
### How to Use:
1. **Enter a Query**: Type a natural language query like "algorithms for sorting" or "operating system concepts"
2. **Filter Results** (Optional): Use the sidebar to filter by topic and difficulty level
3. **View Results**: Click on each result to expand and see the answer and AI-generated explanation

### Example Queries:
- "Data structures interview questions about trees"
- "Algorithms for sorting"
- "Operating system concurrency concepts"
- "Database normalization"
- "Network protocols TCP and UDP"
""")

# Footer
st.markdown("---")