import streamlit as st
import json
from datetime import datetime, timedelta

st.set_page_config(page_title="RegulatoryRadar", layout="wide")
st.title("RegulatoryRadar - Global Compliance Intelligence AI")

# Input sections
st.sidebar.header("Company Profile")
company_profile_json = st.sidebar.text_area("Company Profile JSON", 
    '''{
  "company_name": "Example Corp",
  "industry": "FinTech",
  "jurisdictions": ["EU", "US"],
  "data_types_processed": ["Personal Data", "Financial Data"],
  "business_activities": ["Payment Processing", "Data Analytics", "Customer Onboarding"]
}''', height=200)

st.header("New Regulation")
reg_input = st.text_area("Paste Regulation Text or URL", height=150, placeholder="Paste full text or URL here...")

if st.button("Analyze Regulation"):
    if not reg_input:
        st.error("Please provide regulation input")
    else:
        # Mock analysis since no API key
        st.subheader("1. Regulation Summary")
        st.markdown("""
- **Scope**: Applies to organizations processing personal data in the specified jurisdictions.
- **Key Requirements**: Enhanced consent mechanisms and data minimization principles.
- **Penalties**: Fines up to 4% of global turnover.
- **Effective Date**: 6 months from publication.
- **Affected Entities**: Controllers and processors of sensitive data.
        """)
        
        st.subheader("2. Business Impact Score")
        st.error("**Critical**")
        st.write("Rationale: Directly impacts data processing activities in EU jurisdiction with high fines and strict requirements matching company's FinTech operations.")
        
        st.subheader("3. Impact Mapping to Company Activities")
        st.write("- Payment Processing: Must implement new consent flows (Article 7)")
        st.write("- Customer Onboarding: Update data collection practices (Article 5)")
        st.write("- Data Analytics: Review processing legal basis (Article 6)")
        
        st.subheader("4. Compliance Action Plan")
        plan = [
            {"task": "Review and update consent mechanisms", "owner_role": "Legal Counsel", "deadline_days": 30, "priority": "High", "resource_link": "https://example-reg.com/art7"},
            {"task": "Conduct gap analysis on data processing", "owner_role": "Compliance Officer", "deadline_days": 45, "priority": "High", "resource_link": "Internal Policy Doc"},
            {"task": "Train staff on new requirements", "owner_role": "HR Manager", "deadline_days": 60, "priority": "Medium", "resource_link": ""},
        ]
        for item in plan:
            st.write(f"**{item['task']}** - Owner: {item['owner_role']} | Deadline: {item['deadline_days']} days | Priority: {item['priority']}")
        
        st.subheader("5. Policies to Update")
        st.write("- Data Protection Policy (update Articles 5,6,7 references)")
        st.write("- Privacy Notice for Customers")
        
        # Full profile display
        try:
            profile = json.loads(company_profile_json)
            st.json(profile)
        except:
            st.warning("Invalid JSON profile")