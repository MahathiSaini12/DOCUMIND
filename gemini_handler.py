import os
from google import genai
from dotenv import load_dotenv
from google.genai import errors

load_dotenv()

# 1. Create Gemini client
import os
import streamlit as st

from google import genai
from dotenv import load_dotenv
from google.genai import errors

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY") or st.secrets["GEMINI_API_KEY"]

MODEL = os.getenv("GEMINI_MODEL") or st.secrets["GEMINI_MODEL"]

client = genai.Client(api_key=api_key)
def stream_generator(gemini_response,interaction_info):
    for event in gemini_response:
      if event.event_type=="interaction.created":
            interaction_info["interaction_id"]=event.interaction.id
      if event.event_type=="step.delta":
        if event.delta.type=="text":
             if event.delta.text:
                yield event.delta.text 

def get_gemini_response(pdf_text,question,previous_interaction_id):
   system_instruction = """
    You are Study Buddy AI.
    Explain concepts in simple language.
    Use the uploaded notes when answering.
    Give examples whenever useful.
    Keep answers concise.
    """

    # Include PDF notes in the first interaction
   if previous_interaction_id is None:
        prompt = f"""
        Here are the student's notes:
        {pdf_text}
        Student's question:
        {question}
        """

   else:
        # Continue the existing conversation
        prompt = question
   try:

        gemini_response= client.interactions.create(
            model=MODEL,
            input=prompt,
            system_instruction=system_instruction,
            previous_interaction_id=previous_interaction_id,
            stream=True,
            store=True
        )       
        interaction_info={
           "interaction_id":None
        }
    
        streamed_response=stream_generator(gemini_response,interaction_info)

        total_response_after_streaming="".join(streamed_response)
        return  total_response_after_streaming,interaction_info["interaction_id"]

   except errors.APIError as e:
    if e.code == 429:
        raise RuntimeError(
            "Sorry! The AI service has reached its usage limit. "
            "Please try again later."
        ) from e

    raise RuntimeError(
        "Something went wrong while generating your answer. Please try again."
    ) from e