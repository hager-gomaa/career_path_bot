import streamlit as st
import requests

st.set_page_config (page_title="Career path bot", layout="centered")

#API link
API_URL = "http://127.0.0.1:8000/predict/"

# made session 
if "messages" not in st.session_state:
    st.session_state.messages = []

st.title("Career path bot")
st.markdown("**Chat with me to discover careers that match your interests!**")

# display messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# user input
user_input = st.chat_input("Describe your skills or interests...")

if user_input:
    #save user input messages
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # send API input
    response = requests.post(API_URL, json={"text": user_input})

    if response.status_code == 200:
        data = response.json()
        # 1- show career matches
        reply = "**Here are some careers you might like:**\n\n"
        for match in data["matches"]:
            reply += f" **{match['title']}** — {match['description']}\n\n"
        
        # 2- Add real jobs and courses for each match
        for item in data["jobs_courses_for_matches"]:
            reply += f"\n\n**Jobs for {item['predicted_job']}:**\n"
            if item["real_jobs"]:
                for job in item["real_jobs"]:
                    reply += f"- **{job['title']}** at *{job['company']}* — {job['location']} \n"
                    reply += f" [Apply Here]({job['url']})\n\n"
            else:
                reply += "No job results found.\n\n"

            # 3- Add recommended courses
            reply += f"\n**Courses for {item['predicted_job']}:**\n"
            if item["courses"]:
                for course in item["courses"]:
                    reply += f"- **{course['title']}** — *{course['channel']}*\n"
                    reply += f"[Watch]({course['url']})\n\n"
            else:
                reply += "- No courses found.\n\n"



    else:
        reply = "Sorry, I couldn't get a response from the server."

    # display response
    with st.chat_message("assistant"):
        st.markdown(reply)

# save response
    st.session_state.messages.append({"role": "assistant", "content": reply})
