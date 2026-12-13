import streamlit as st
from pdf_handler import extracted_text
from gemini_handler import get_gemini_response
st.set_page_config(page_icon="📚",page_title="DOCUMIND")


st.title("✦ DocuMind")
st.markdown(
    "**Your Documents. Smarter Answers.**"
)
st.caption("AI-powered document assistant")


USER_AVATAR = "🧑‍🎓"
BOT_AVATAR = "🌼"


if "pdf_text" not in st.session_state:
   st.session_state.pdf_text=None
pdf=st.file_uploader("upload notes here: ",type=["pdf"])
if pdf is not None:
 st.session_state.pdf_text=extracted_text(pdf)
else:
   st.write("Do not wanna upload any pdf?")
if "messages" not in st.session_state:
   st.session_state.messages=[]
if "interaction_id" not in st.session_state:
 st.session_state.interaction_id=None

#displaying previous conversation here
for msg in st.session_state.messages:
    avatar = USER_AVATAR if msg["role"] == "user" else BOT_AVATAR
    with st.chat_message(msg["role"], avatar=avatar):
        st.write(msg["content"])

question_here=st.chat_input("ur question : ")
if question_here:
 # appending the current question asked by user 
    data_to_be_sent={ 
    "role":"User",
    "content":f"Student question : {question_here}"      
    }
 # appending messages sent by user to our list
    st.session_state.messages.append(data_to_be_sent)
    with st.chat_message("user", avatar=USER_AVATAR):
        st.write(" ",question_here)

 #sending question asked by user to gemini 
 # and getting the response back 
    previous_interaction_id=None   
    
    
    response,new_interaction_id=get_gemini_response(st.session_state.pdf_text,question_here,st.session_state.interaction_id)
    st.session_state.interaction_id=new_interaction_id
    st.write("Gemini Responding in few sec's ....")

    data_received={
    "role":"Assistant",
    "content":response
   }
    st.session_state.messages.append(data_received)
    with st.chat_message("assistant", avatar=BOT_AVATAR):
        with st.spinner("Thinking..."):
         st.write(" ",response)


