import json
import random

def generate_questions():
    topics = [
        "Data Structures",
        "Algorithms",
        "Operating Systems",
        "DBMS",
        "Computer Networks"
    ]
    difficulties = ["Easy", "Medium", "Hard"]
    
    questions = []
    
    # Base templates
    templates = {
        "Data Structures": [
            ("What is a {ds}?", "A {ds} is a data structure..."),
            ("Explain the difference between {ds1} and {ds2}.", "{ds1} is... whereas {ds2} is..."),
            ("How do you implement a {ds}?", "To implement a {ds}, you..."),
            ("What are the use cases of {ds}?", "Use cases for {ds} include..."),
            ("What is the time complexity of operation X in {ds}?", "The time complexity is O(...).")
        ],
        "Algorithms": [
            ("What is {algo}?", "{algo} is an algorithm that..."),
            ("Explain the time complexity of {algo}.", "The time complexity of {algo} is O(...)."),
            ("When would you use {algo} over {algo2}?", "You would use {algo} when..."),
            ("How does {algo} work?", "{algo} works by..."),
            ("What is the space complexity of {algo}?", "The space complexity is O(...).")
        ],
        "Operating Systems": [
            ("What is {concept} in OS?", "{concept} is..."),
            ("Explain {concept}.", "{concept} refers to..."),
            ("What is the difference between {concept1} and {concept2}?", "{concept1} is... while {concept2} is..."),
            ("How does OS handle {concept}?", "The OS handles it by..."),
            ("Why is {concept} important?", "It is important because...")
        ],
        "DBMS": [
            ("What is {concept} in a database?", "{concept} is..."),
            ("What are the properties of {concept}?", "The properties include..."),
            ("Explain the difference between {c1} and {c2}.", "{c1} is... whereas {c2} is..."),
            ("Write a query to {action}.", "SELECT * FROM..."),
            ("What is the purpose of {concept}?", "The purpose is to...")
        ],
        "Computer Networks": [
            ("What is {concept}?", "{concept} is a network..."),
            ("Explain the OSI layer for {concept}.", "It operates at the... layer."),
            ("What is the difference between {p1} and {p2}?", "The difference is..."),
            ("How does {concept} work?", "It works by..."),
            ("Why do we need {concept}?", "We need it because...")
        ]
    }
    
    fillers = {
        "Data Structures": ["Binary Search Tree", "AVL Tree", "Hash Table", "Linked List", "Stack", "Queue", "Heap", "Graph", "Trie"],
        "Algorithms": ["Quick Sort", "Merge Sort", "Dijkstra's", "A*", "Binary Search", "DFS", "BFS", "Dynamic Programming", "Kruskal's"],
        "Operating Systems": ["Paging", "Segmentation", "Deadlock", "Mutex", "Semaphore", "Virtual Memory", "Process", "Thread", "Context Switch"],
        "DBMS": ["ACID properties", "Normalization", "Index", "Primary Key", "Foreign Key", "Transaction", "View", "Stored Procedure", "Trigger"],
        "Computer Networks": ["TCP", "UDP", "IP", "DNS", "HTTP", "HTTPS", "Router", "Switch", "OSI Model"]
    }

    q_id = 1
    for topic in topics:
        for _ in range(100):
            template = random.choice(templates[topic])
            difficulty = random.choice(difficulties)
            
            # Simple replacement
            q_text = template[0]
            a_text = template[1]
            for word in fillers[topic]:
                if "{ds}" in q_text:
                    q_text = q_text.replace("{ds}", word)
                    a_text = a_text.replace("{ds}", word)
                elif "{algo}" in q_text:
                    q_text = q_text.replace("{algo}", word)
                    a_text = a_text.replace("{algo}", word)
                elif "{concept}" in q_text:
                    q_text = q_text.replace("{concept}", word)
                    a_text = a_text.replace("{concept}", word)
            
            # Fallback for unreplaced tokens
            q_text = q_text.replace("{ds1}", "Stack").replace("{ds2}", "Queue")
            a_text = a_text.replace("{ds1}", "Stack").replace("{ds2}", "Queue")
            q_text = q_text.replace("{algo2}", "Bubble Sort")
            a_text = a_text.replace("{algo2}", "Bubble Sort")
            q_text = q_text.replace("{concept1}", "Paging").replace("{concept2}", "Segmentation")
            a_text = a_text.replace("{concept1}", "Paging").replace("{concept2}", "Segmentation")
            q_text = q_text.replace("{c1}", "SQL").replace("{c2}", "NoSQL")
            a_text = a_text.replace("{c1}", "SQL").replace("{c2}", "NoSQL")
            q_text = q_text.replace("{p1}", "TCP").replace("{p2}", "UDP")
            a_text = a_text.replace("{p1}", "TCP").replace("{p2}", "UDP")
            q_text = q_text.replace("{action}", "find duplicate emails")
            
            if q_id == 1:
                questions.append({
                    "id": q_id,
                    "topic": "Data Structures",
                    "difficulty": "Easy",
                    "question": "What is a Binary Search Tree?",
                    "answer": "A Binary Search Tree is a tree data structure where the left subtree contains smaller values and the right subtree contains larger values."
                })
            else:
                questions.append({
                    "id": q_id,
                    "topic": topic,
                    "difficulty": difficulty,
                    "question": q_text,
                    "answer": f"[{topic}] {a_text} (Detailed explanation would go here in a real dataset.)"
                })
            q_id += 1

    with open("data/interview_questions_500.json", "w") as f:
        json.dump(questions, f, indent=4)
        
    print(f"Generated {len(questions)} questions.")

if __name__ == "__main__":
    generate_questions()
