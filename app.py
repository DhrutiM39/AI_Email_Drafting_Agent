import streamlit as st
from llm_helper import generate_email, split_email
from email_sender import send_email

st.set_page_config(page_title="AI Email Agent", page_icon="📧")

st.title("🤖 AI Email Drafting Agent")

st.write("Generate and send professional emails using AI.")

receiver = st.text_input("Receiver Email")

prompt = st.text_area(
    "What email do you want to write?",
    placeholder="Example: Write a leave email to my HOD because I have fever for 2 days."
)

if st.button("Generate Email"):

    if receiver == "" or prompt == "":
        st.warning("Please fill all fields.")
    else:

        with st.spinner("Generating Email..."):

            response = generate_email(prompt)

        subject, body = split_email(response)

        st.session_state.subject = subject
        st.session_state.body = body
        st.session_state.receiver = receiver


if "subject" in st.session_state:

    st.subheader("Generated Email")

    st.text_input("Subject", value=st.session_state.subject, key="subject_edit")

    st.text_area(
        "Body",
        value=st.session_state.body,
        height=250,
        key="body_edit"
    )

    if st.button("📨 Send Email"):

        send_email(
            st.session_state.receiver,
            st.session_state.subject_edit,
            st.session_state.body_edit
        )

        st.success("✅ Email Sent Successfully!")