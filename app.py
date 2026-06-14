import streamlit as st
from database import init_db
from graph import support_graph

init_db()

st.set_page_config(page_title="Banking Support Agent", page_icon="🏦")
st.title("🏦 Banking Customer Support AI Agent")

if "history" not in st.session_state:
    st.session_state.history = []

with st.form("input_form"):
    customer_name = st.text_input("Your Name", placeholder="e.g. Priya Sharma")
    user_message = st.text_area("Your Message", placeholder="Type your feedback or query...")
    submitted = st.form_submit_button("Submit")

if submitted and user_message and customer_name:
    with st.spinner("Processing..."):
        result = support_graph.invoke({
            "user_message": user_message,
            "customer_name": customer_name,
            "intent": "",
            "response": ""
        })

    st.success("Response:")
    st.write(result["response"])
    st.info(f"**Detected Intent:** `{result['intent']}`")

    st.session_state.history.append({
        "name": customer_name,
        "message": user_message,
        "intent": result["intent"],
        "response": result["response"]
    })

if st.session_state.history:
    st.markdown("---")
    st.subheader("📋 Session History")
    for entry in reversed(st.session_state.history):
        with st.expander(f"{entry['name']} — {entry['intent']}"):
            st.write(f"**Message:** {entry['message']}")
            st.write(f"**Response:** {entry['response']}")