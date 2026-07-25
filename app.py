import streamlit as st

st.set_page_config(page_title="Fake Email Detector", page_icon="🛡️")

st.title("🛡️ Fake Email Detector")
st.write("Paste an email body below to check if it's safe or suspicious!")

email_text = st.text_area("Email Content:", height=180, placeholder="Paste email text here...")

if st.button("Scan Email", type="primary"):
    if not email_text.strip():
        st.warning("Please paste some text first!")
    else:
        phishing_keywords = ["urgent", "bank", "account locked", "verify", "winner", "click here", "password"]
        is_suspicious = any(word in email_text.lower() for word in phishing_keywords)
        
        if is_suspicious:
            st.error("⚠️ WARNING: This email looks like a FAKE / PHISHING email!")
        else:
            st.success("✅ SAFE: This email appears legitimate.")
