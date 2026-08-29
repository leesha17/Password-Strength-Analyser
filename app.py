import streamlit as st
from src.analyzer import evaluate_password
from src.breach_checker import check_pwned_api
from src.generator import generate_strong_password

st.title("🛡️ Password Strength & Risk Engine")

password = st.text_input("Enter a password to test:", type="password")

if password:
    results = evaluate_password(password)
    pwned_count = check_pwned_api(password)
    
    st.subheader(f"Strength Rating: {results['strength']}")
    st.progress(min(int(results['entropy_bits']), 100) / 100)
    st.write(f"**Entropy:** {results['entropy_bits']} bits")
    
    if pwned_count > 0:
        st.error(f"⚠️ Warning: This password appeared in {pwned_count:,} public data breaches!")
        st.info(f"Suggested Strong Alternative: `{generate_strong_password()}`")
    else:
        st.success("✅ No data breaches found for this password pattern!")