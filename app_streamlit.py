import streamlit as st
from src.pipeline import run_pipeline

# --- UI Setup ---
st.set_page_config(
    page_title="Company XYZ Support AI",
    page_icon="🏢",
    layout="centered"
)

st.title("🏢 Company XYZ Customer Support AI")
st.write(
    "Enter a customer issue below, and our AI will summarize it, suggest actions, "
    "and provide a draft reply you can send to the customer."
)

# --- User Input ---
st.header("1️⃣ Enter Customer Issue")
sample_issues = [
    "iOS app crashes on login",
    "Cannot reset password",
    "Refund for wrong invoice"
]
user_issue = st.selectbox("Or select a sample issue:", sample_issues)
user_issue = st.text_area("Or type your issue here:", value=user_issue, height=80)

# --- Number of documents to retrieve (fake for now) ---
st.header("Number of relevant docs to retrieve (for future LLM context)")
num_docs = st.slider("Select number of docs:", 1, 10, 3)

# --- Run Pipeline Button ---
if st.button("Analyze Issue"):
    if user_issue.strip() == "":
        st.warning("Please enter a customer issue to analyze.")
    else:
        with st.spinner("Processing..."):
            result = run_pipeline(user_issue)

        # --- Display Results ---
        st.header("2️⃣ Classification & Urgency")
        st.metric(label="Issue Classification", value=result["classification"])
        st.metric(label="Urgency Score", value=result["urgency_score"])

        st.header("3️⃣ AI Output (Readable)")
        ai_output = result["ai_output"]
        st.subheader("Issue Summary:")
        st.write(ai_output["issue_summary"])
        st.subheader("Draft Reply:")
        st.code(ai_output["draft_reply"])
        st.subheader("Recommended Actions:")
        for idx, action in enumerate(ai_output["recommended_actions"], 1):
            st.write(f"{idx}. {action}")

        st.header("4️⃣ AI Output (Structured JSON)")
        st.json(ai_output)