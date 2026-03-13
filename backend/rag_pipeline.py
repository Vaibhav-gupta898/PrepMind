import google.generativeai as genai
from typing import List, Dict, Any
import os

class RAGPipeline:
    """
    Class to handle Retrieval-Augmented Generation using Google Gemini API.
    If no API key is provided, generates simple explanations from the provided answers.
    """
    def __init__(self, api_key: str = None, model_name: str = "gemini-1.5-flash"):
        """
        Initialize the RAG pipeline with Gemini API (optional).

        Args:
            api_key (str): Google Gemini API key (optional).
            model_name (str): Name of the Gemini model to use.
        """
        self.model = None
        if api_key:
            try:
                genai.configure(api_key=api_key)
                self.model = genai.GenerativeModel(model_name)
            except Exception as e:
                print(f"Warning: Gemini API initialization failed: {e}. Using fallback explanations.")

    def generate_explanation(self, question: str, answer: str, context: str = "") -> str:
        """
        Generate an explanation for a question using the answer and optional context.

        Args:
            question (str): The interview question.
            answer (str): The provided answer.
            context (str): Additional context from retrieved questions.

        Returns:
            str: Generated explanation.
        """
        # If Gemini API is available, use it
        if self.model:
            try:
                prompt = f"""You are an AI interview preparation assistant. Based on the following interview question and answer, provide a clear, detailed explanation suitable for students preparing for technical interviews.

Question: {question}
Answer: {answer}

{f"Additional Context: {context}" if context else ""}

Explanation:"""
                response = self.model.generate_content(prompt)
                return response.text.strip()
            except Exception as e:
                print(f"Warning: Gemini API call failed: {e}. Using fallback explanation.")
        
        # Fallback: Enhanced explanation from the provided answer
        return f"""Comprehensive Explanation:

{answer}

Key Points:
- This is a fundamental concept in technical interviews
- Understanding this topic will help you answer related questions effectively
- Try to provide examples and use cases when discussing this topic in an interview

Tips for Answering:
- Start with a clear definition
- Provide concrete examples
- Explain the practical applications
- Mention related concepts or trade-offs if applicable"""

    def generate_explanations(self, retrieved_questions: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Generate explanations for a list of retrieved questions.

        Args:
            retrieved_questions (List[Dict[str, Any]]): List of retrieved question dictionaries.

        Returns:
            List[Dict[str, Any]]: List with added explanations.
        """
        for q in retrieved_questions:
            context = "\n".join([f"Related: {rq['question']} - {rq['answer']}" for rq in retrieved_questions if rq['id'] != q['id']])
            q["explanation"] = self.generate_explanation(q["question"], q["answer"], context)
        return retrieved_questions