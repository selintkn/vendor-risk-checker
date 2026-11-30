import os
from dotenv import load_dotenv
import streamlit as st
from google import genai
from google.genai import types

load_dotenv()

st.set_page_config(page_title="AI Vendor Risk Triage", page_icon="🛡️")
st.title("🛡️ AI Vendor Risk & Compliance Checker")
st.write("Paste a vendor security summary below to check for core GRC control gaps.")

api_key = os.getenv("GEMINI_API_KEY") or st.sidebar.text_input(
    "Enter your Gemini API Key", type="password"
)

policy_text = st.text_area(
    "Vendor Security Policy / Overview",
    height=220,
    placeholder="Paste vendor security documentation here..."
)

SYSTEM_PROMPT = """
You are an Information Security GRC Analyst. Review the provided vendor security summary against 5 baseline controls:
1. Encryption (in transit & at rest)
2. Multi-Factor Authentication (MFA)
3. Incident Response & Breach Notification SLA
4. Data Retention & Deletion Policy
5. Role-Based Access Control (RBAC)

Output your response in clean Markdown with three sections:
1. **Control Gap Table**: Columns for Control, Status (Pass / Missing / Unclear), and Evidence/Notes.
2. **Business Risk Summary**: 2-3 sentences explaining the business impact of any missing or unclear controls in plain language.
3. **Vendor Follow-Up Questions**: 2 specific questions to send the vendor before signing a contract.
"""

if st.button("Run Risk Assessment"):
    if not api_key:
        st.error("Please add your GEMINI_API_KEY to .env or enter it in the sidebar.")
    elif not policy_text.strip():
        st.warning("Please paste some vendor text to analyze.")
    else:
        with st.spinner("Analyzing controls..."):
            client = genai.Client(api_key=api_key.strip())
            models_to_try = [
                "gemini-3.8-flash",
                "gemini-3.5-flash-lite",
                "gemini-4-hydrogen",
            ]
            success = False
            last_error = ""

            for model_name in models_to_try:
                try:
                    response = client.models.generate_content(
                        model=model_name,
                        contents=policy_text,
                        config=types.GenerateContentConfig(
                            system_instruction=SYSTEM_PROMPT,
                        ),
                    )
                    st.markdown(response.text)
                    st.caption(f"Analyzed using `{model_name}`")
                    success = True
                    break
                except Exception as e:
                    last_error = str(e)
                    if "503" in last_error or "429" in last_error or "404" in last_error:
                        continue
                    else:
                        break

            if not success:
                st.error(f"All models are currently busy. Please wait 30 seconds and try again. Details: {last_error}")