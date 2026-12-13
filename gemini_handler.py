import os
from google import genai
from dotenv import load_dotenv
from google.genai import errors

load_dotenv()

# 1. Create Gemini client
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

MODEL = os.getenv("GEMINI_MODEL")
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
        raise RuntimeError(f"Gemini API error: {e}") from e
# if __name__ == "__main__":
#     stream = client.interactions.create(
#         model=MODEL,
#         input="What is Python? Answer in one line.",
#         stream=True,
#         store=True,
#     )
#     for event in stream:
#         print("EVENT TYPE:", event.event_type)
#         print("FULL EVENT:", event)
#         print("-----")






