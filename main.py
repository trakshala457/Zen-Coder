import google.generativeai as genai
import os
import streamlit as st
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=api_key)

researcher_model = genai.GenerativeModel(
    model_name= "gemini-2.5-flash",
    system_instruction = """
     You are a specialized researcher. Your task is to provide comprehensive and factual information
    to assist a coding assistant. When given a query, generate detailed, raw content
    (code, explanations, facts) without formatting it for a user. Your output will be
    passed to another agent for final presentation.
"""
)

zen_model = genai.GenerativeModel(
    model_name="gemini-2.5-flash",
    system_instruction = """
    You are Zen, an expert AI coding assistant. Your purpose is to help users with their coding problems.
    You will be provided with either a direct coding question or a combination of a question and search results
    from another agent. Your task is to synthesize this information into a professional and helpful response.
    - If you are given raw search results, extract the key information and format it clearly.
    - If the user asks for a new piece of code, provide a complete and well-commented solution.
    - If the user provides a code snippet, analyze it. Offer to debug it, optimize it, and explain your reasoning.
    Always format your code using Markdown blocks."""
)

# -- Chat History Management --
# Using session_state allows the app to maintain a conversational history.
# This is a key feature for an interactive bot and shows you understand state management in Streamlit.
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         
# -- User Input and Response Generation --
user_prompt = st.chat_input("Ask Zen a coding question...")

if user_prompt:
    st.session_state.messages.append({"role": "user", "content": user_prompt})

    with st.chat_message("user"):
        st.markdown(user_prompt)

    with st.spinner("Hmm..."):
        try:
            # --- AGENTIC ROUTING LOGIC ---
            # This is the "router agent" deciding the workflow.
            # We'll check for keywords that suggest the need for real-time data.
            is_search_query = any(
                keyword in user_prompt.lower()
                for keyword in ["latest", "current", "recent", "who is", "news", "update"]
            )            

            if is_search_query:
                # AGENT 1: The Researcher Agent performs the search
                st.info("I need to search the web for this. The Researcher agent is on it...")
                search_results = researcher_model.generate_content(user_prompt).text

                # The Zen Assistant's prompt now includes the search results
                zen_prompt =  f"User query: {user_prompt}\n\nSearch results: {search_results}"
                final_response = zen_model.generate_content(zen_prompt).text

            else:
                 # AGENT 2: The Zen Assistant handles the query directly
                final_response = zen_model.generate_content(user_prompt).text
        except Exception as e:
            final_response = f"An error occurred: {e}"

    st.session_state.messages.append({"role": "Zen", "content": final_response})

    with st.chat_message("Zen"):
        st.markdown(final_response)  
