import os
import streamlit as st
from engine import extract, chunks, index, workflow
st.set_page_config(page_title='AI DataPro', page_icon='✦', layout='wide', initial_sidebar_state='collapsed')
st.markdown('''<style>
.stApp {background: radial-gradient(ellipse at 50% 8%,#eee9ff 0%,#f8f9ff 32%,#ffffff 65%); color:#202039;}
[data-testid="stHeader"] {background:transparent;}
.block-container {max-width:1100px;padding-top:2rem;padding-bottom:3rem;}
.brand {font-size:23px;font-weight:800;letter-spacing:-1px;color:#25243d;}
.hero {text-align:center;padding:45px 10px 28px;}
.hero h1 {font-size:clamp(36px,5vw,62px);line-height:1.08;letter-spacing:-2px;margin:12px 0;color:#202039;}
.hero p {font-size:18px;color:#62627a;max-width:650px;margin:16px auto;}
.eyebrow {color:#6551c8;font-size:12px;font-weight:700;letter-spacing:2px;}
[data-testid="stFileUploaderDropzone"] {background:#f8f7ff;border:1px dashed #b5a9ec;border-radius:16px;padding:24px;}
[data-testid="stVerticalBlockBorderWrapper"] {background:#fff;border-radius:20px;}
.stButton button[kind="primary"] {background:#6551d5;border:0;color:white;border-radius:12px;min-height:48px;font-weight:650;}
.step {padding:18px 0;color:#53536b;}.step b {color:#26243c;font-size:17px;}.num {color:#6551d5;font-size:13px;font-weight:700;}
</style>''',unsafe_allow_html=True)
@st.cache_resource
def embeddings():
    from langchain_huggingface import HuggingFaceEmbeddings
    return HuggingFaceEmbeddings(model_name='sentence-transformers/all-MiniLM-L6-v2',encode_kwargs={'normalize_embeddings':True})
left,right=st.columns([3,2])
with left: st.markdown('<div class="brand">✦ AI DataPro</div>',unsafe_allow_html=True)
with right:
    with st.popover('⚙ API settings',use_container_width=True):
        key=os.getenv('GROQ_API_KEY') or st.text_input('Groq API key',type='password',key='api_key')
        model=st.text_input('Groq model',value=os.getenv('GROQ_MODEL','openai/gpt-oss-20b'))
        st.caption('Your key is not included in downloads.')
st.markdown('''<div class="hero"><span class="eyebrow">AI-POWERED DOCUMENT INTELLIGENCE</span><h1>Turn documents into<br>clear, actionable insights.</h1><p>Upload your files, discover key information and ask questions with answers grounded in your own documents.</p></div>''',unsafe_allow_html=True)
if 'upload_version' not in st.session_state: st.session_state.upload_version=0
with st.container(border=True):
    st.subheader('Start with your documents')
    st.caption('PDF, Word, PowerPoint, spreadsheets, text, structured files and images · 10 MB per file')
    files=st.file_uploader('Choose files',accept_multiple_files=True,type=['pdf','docx','pptx','xlsx','csv','txt','md','html','xml','json','png','jpg','jpeg'],key=f"upload_{st.session_state.upload_version}",label_visibility='collapsed')
    a,b=st.columns([3,1])
    with a: process=st.button('Process documents →',type='primary',disabled=not files,use_container_width=True)
    with b:
        if st.button('Clear workspace',use_container_width=True):
            for k in ['store','records','answer']: st.session_state.pop(k,None)
            st.session_state.upload_version+=1; st.rerun()
    if process:
        for k in ['store','records','answer']: st.session_state.pop(k,None)
        records=[]
        with st.spinner('Extracting text and building the search index… First run may download the embedding model.'):
            for f in files:
                try:
                    if f.size>10*1024*1024: raise ValueError('Maximum 10 MB per file')
                    text=extract(f.name,f.getvalue())
                    if not text.strip(): raise ValueError('No text extracted')
                    records.extend(chunks(f.name,text))
                except Exception as e: st.warning(f'{f.name}: {e}')
            if records:
                try:
                    st.session_state.store=index(records,embeddings()); st.session_state.records=records
                except Exception as e: st.error(f'Indexing failed: {e}')
    st.caption('Privacy: use non-sensitive files. Retrieved excerpts are sent to Groq; the index is session-only.')
if 'store' in st.session_state:
    st.success(f"Ready to explore · {len(st.session_state.records)} indexed chunks")
    with st.container(border=True):
        st.subheader('Explore your documents')
        mode=st.radio('Choose a task',['Ask a question','Summarize retrieved content','Extract structured information'],horizontal=True)
        question=st.text_area('Your question or instructions',placeholder='What are the key findings in this document?')
        if not key: st.info('Enter your Groq API key in API settings above.')
        if st.button('Generate insights →',type='primary',disabled=not(key and question.strip())):
            st.session_state.pop('answer',None)
            try:
                from langchain_groq import ChatGroq
                prompt={'Ask a question':'','Summarize retrieved content':'Summarize the relevant excerpts for: ','Extract structured information':'Return structured JSON where possible for: '}[mode]+question
                with st.spinner('Retrieving evidence and generating insights…'):
                    st.session_state.answer=workflow(st.session_state.store,ChatGroq(api_key=key,model=model,temperature=0)).invoke({'question':prompt})
            except Exception: st.error('Generation failed. Check your API key, model and connection.')
        if 'answer' in st.session_state:
            result=st.session_state.answer
            st.divider(); st.subheader('AI insights'); st.markdown(result['answer']); st.caption('Retrieved sources: '+', '.join(result['sources']))
            with st.expander('View retrieved evidence'): st.text(result['context'])
            st.download_button('Download answer',result['answer'],file_name='datapro-answer.txt')
st.divider(); st.subheader('From information to understanding, in three steps')
for col,(n,t,d) in zip(st.columns(3),[('01','Upload','Add one or more documents to your workspace.'),('02','Process','Extract text and create a semantic search index.'),('03','Explore','Ask questions, retrieve evidence and export answers.')]):
    with col: st.markdown(f'<div class="step"><span class="num">STEP {n}</span><br><b>{t}</b><br>{d}</div>',unsafe_allow_html=True)
st.divider(); st.caption('AI DataPro · Document intelligence · RAG workspace')
