import streamlit as st

from analysis import analyze_resume

st.set_page_config('Resume Analyzer', page_icon='🛡️')

st.title('RESUME ANALYZER USING AI 🤖🧠🇦🇮👾')

st.header(':blue[AI Powered Resume Analyzer with given Job description using AI🚀 ]')

st.subheader(':red[This page helps you to compare the resume and given job description and provide the ATS score, probablity, skills, improvement, SWOT analysis, etc...]')

st.sidebar.subheader('Drop your resume here 📋')

pdf_doc = st.sidebar.file_uploader('Click here', type=['pdf'])

st.sidebar.markdown('Designed by Rakie')
st.sidebar.markdown('Git-hub : https://github.com/Lingesh-J/resume_analyzer.ai')

job_des = st.text_area('Copy and Paste the JD here⤷', max_chars=10000)

submit = st.button('Get results 🏆')

if submit:
    with st.spinner('Loading...'):
        analyze_resume(pdf_doc, job_des)