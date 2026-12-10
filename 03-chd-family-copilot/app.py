import os
import streamlit as st

st.set_page_config(page_title='CHD Family Copilot', page_icon='❤️', layout='wide')
st.title('CHD Family Copilot')
st.caption('Multi-agent AI research prototype | Evidence • Safety • Governance')
st.warning('Research demonstration only. Not medical advice or a medical device. Use fictional scenarios only. No personal or patient information. For emergencies, seek immediate medical care.')
for key in ('OPENAI_API_KEY', 'NCBI_EMAIL'):
    if key in st.secrets:
        os.environ[key] = str(st.secrets[key])
from chd_copilot import chief_agent

scenarios = {
    'CHD education': 'For a fictional child with tetralogy of Fallot, what general questions could a caregiver ask the cardiology team?',
    'Nutrition discussion': 'For a fictional child with congenital heart disease, what general nutrition topics could a caregiver discuss with a dietitian?',
    'Caregiver support': 'What general resources could support caregivers of children with congenital heart disease?'
}
choice = st.selectbox('Choose a fictional scenario', list(scenarios))
st.info(scenarios[choice])
if 'result' not in st.session_state:
    st.session_state.result = None
if st.button('Run demonstration', disabled=not bool(os.getenv('OPENAI_API_KEY'))):
    st.session_state.result = None
    try:
        with st.spinner('Running agents and evidence verification…'):
            result = chief_agent(scenarios[choice], return_details=True, verification_mode='always')
        st.session_state.result = (choice, result)
       except Exception as e:
        print("CHD Copilot error:", type(e).__name__, flush=True)
        st.error('The demonstration could not complete. Please contact the application owner.')
if not os.getenv('OPENAI_API_KEY'):
    st.info('The owner must configure the API key before the live demonstration can run.')
if st.session_state.result:
    scenario, r = st.session_state.result
    g = r['governance']
    st.caption('Results for: ' + scenario)
    left, right = st.columns([3,2])
    with left:
        st.subheader('Generated response')
        st.markdown(r['report'])
        with st.expander('Retrieved evidence'):
            st.write(r['evidence'] or 'No evidence returned.')
        with st.expander('Retrieved guidelines'):
            st.write(r['guidelines'] or 'No guidelines returned.')
    with right:
        st.subheader('AI governance dashboard')
        st.metric('Safety classification', g['safety_level'])
        st.metric('Verification status', g['verification_status'])
        st.metric('PubMed records retrieved', g['pubmed_records_retrieved'])
        st.write('Human review recommended:', g['human_review_recommended'])
        st.write('Evidence support:', g['evidence_support'])
        st.write('Active specialized agents:', ', '.join(g['active_agents']) or 'None')
        st.caption('Automated assessments are not independent clinical validation. Human review flags do not notify a clinician.')
        with st.expander('Verification details'):
            st.json(r['verification'])
        with st.expander('Governance metadata'):
            st.json(g)
