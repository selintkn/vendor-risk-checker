# vendor-risk-checker
# 🛡️ AI Vendor Risk & Compliance Checker

A lightweight, AI-assisted Governance, Risk, and Compliance (GRC) triage tool built with **Python**, **Streamlit**, and the **Google Gemini API**. It evaluates third-party vendor security documentation against baseline cybersecurity controls to accelerate initial vendor risk reviews.

## 🎯 GRC Problem & Purpose
During third-party risk management (TPRM) intake, GRC analysts manually read dense vendor trust centers, SOC 2 summaries, and privacy policies to spot missing controls before escalation. This tool automates first-pass control gap detection and translates technical gaps into plain-language business impact and vendor follow-up questions.

## 🔍 Baseline Controls Evaluated
The triage engine evaluates vendor documentation across five foundational control domains (aligned with NIST SP 800-53 / SOC 2 Common Criteria):
1. **Encryption** (in transit & at rest)
2. **Multi-Factor Authentication (MFA)**
3. **Incident Response & Breach Notification SLA**
4. **Data Retention & Deletion Policy**
5. **Role-Based Access Control (RBAC)**

## ⚙️ Architecture & Resilience Features
* **Frontend:** Streamlit web interface for pasting vendor security summaries and reviewing structured Markdown output.
* **AI Triage Engine:** Uses the `google-genai` SDK with structured system instructions to produce a **Control Gap Table**, **Business Risk Summary**, and **Vendor Follow-Up Questions**.
* **Availability / Failover Control:** Implements multi-model fallback across Gemini endpoints to maintain tool availability during upstream API rate limits (`429`) or service congestion (`503`).
* **Secret Management:** API keys are isolated via environment variables (`.env`) and excluded from version control via `.gitignore`.

## 🚀 Run Locally or in GitHub Codespaces

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/](https://github.com/)<selintkn>/vendor-risk-checker.git
   cd vendor-risk-checker
