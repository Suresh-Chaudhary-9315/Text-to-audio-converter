import streamlit as st
import io
import asyncio
import base64
import time
import edge_tts

# 1. Page Configuration (Premium SaaS Dark Mode)
st.set_page_config(
    page_title="VoxAI | Studio Grade Text-to-Speech", 
    page_icon="⚡", 
    layout="centered",
    initial_sidebar_state="collapsed"
)

# 2. Premium Professional CSS Injection
st.markdown("""
    <style>
    @import url('https://googleapis.com');
    
    .stApp {
        background-color: #0B0F19 !important;
        font-family: 'Inter', sans-serif !important;
        color: #F3F4F6 !important;
    }
    
    header, footer {visibility: hidden !important;}
    
    .main-title {
        background: linear-gradient(135deg, #FF3366 0%, #7000FF 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 42px !important;
        font-weight: 800 !important;
        text-align: center;
        letter-spacing: -1px;
        margin-bottom: 5px;
    }
    .main-subtitle {
        color: #9CA3AF !important;
        text-align: center;
        font-size: 16px !important;
        margin-bottom: 40px;
    }

    textarea {
        background-color: #161B26 !important;
        color: #F3F4F6 !important;
        border: 1px solid #2D3748 !important;
        border-radius: 14px !important;
        padding: 15px !important;
    }
    textarea:focus {
        border-color: #7000FF !important;
        box-shadow: 0 0 0 3px rgba(112, 0, 255, 0.15) !important;
    }
    
    div[data-baseweb="select"] > div {
        background-color: #161B26 !important;
        border: 1px solid #2D3748 !important;
        color: #F3F4F6 !important;
    }

    div.stButton > button:first-child {
        background: linear-gradient(90deg, #7000FF 0%, #FF3366 100%) !important;
        color: #FFFFFF !important;
        border: none !important;
        padding: 14px 28px !important;
        font-size: 16px !important;
        font-weight: 600 !important;
        border-radius: 12px !important;
        width: 100%;
        box-shadow: 0 4px 20px rgba(112, 0, 255, 0.25) !important;
    }

    div[data-testid="stDownloadButton"] > button {
        background-color: transparent !important;
        color: #38BDF8 !important;
        border: 1px solid rgba(56, 189, 248, 0.3) !important;
        padding: 10px 20px !important;
        border-radius: 10px !important;
        width: 100%;
    }
    
    .timer-box {
        background-color: #161B26;
        border: 1px dashed #7000FF;
        border-radius: 12px;
        padding: 15px;
        text-align: center;
        font-weight: 600;
        color: #9CA3AF;
        margin-bottom: 20px;
    }
    </style>
""", unsafe_allow_html=True)

# 3. Branding Header Layout
st.markdown('<p class="main-title">VoxAI Audio Studio</p>', unsafe_allow_html=True)
st.markdown('<p class="main-subtitle">Enterprise-grade cloud text-to-speech with full gender and language profiles</p>', unsafe_allow_html=True)

# Initialize background memory blocks
if "audio_base64" not in st.session_state:
    st.session_state.audio_base64 = None
if "raw_bytes" not in st.session_state:
    st.session_state.raw_bytes = None
if "render_summary" not in st.session_state:
    st.session_state.render_summary = ""

# 4. Input Layout Box
text_input = st.text_area(
    "Source Content Script",
    placeholder="Paste or type your manuscript here to render professional voice lines...",
    height=180,
    label_visibility="collapsed"
)

st.markdown("<br>", unsafe_allow_html=True)

# Dynamic Cloud Voice Fetching Engine Routine
async def get_live_voices():
    voices_manager = await edge_tts.VoicesManager.create()
    return voices_manager.voices

# Load server voice metadata configurations storable directly into working environment loops
if "live_voice_map" not in st.session_state:
    try:
        raw_cloud_voices = asyncio.run(get_live_voices())
        target_locales = {"en-US": "English (United States)", "en-IN": "English (India)", "hi-IN": "Hindi (India)", "es-ES": "Spanish (Spain)"}
        structured_map = {name: {"Male Voice": None, "Female Voice": None} for name in target_locales.values()}
        
        for v in raw_cloud_voices:
            locale = v["Locale"]
            if locale in target_locales:
                display_lang = target_locales[locale]
                gender = "Male Voice" if v["Gender"] == "Male" else "Female Voice"
                if structured_map[display_lang][gender] is None:
                    structured_map[display_lang][gender] = v["Name"]
                    
        st.session_state.live_voice_map = structured_map
    except Exception:
        st.session_state.live_voice_map = {
            "English (United States)": {"Male Voice": "en-US-ChristopherNeural", "Female Voice": "en-US-JennyNeural"},
            "English (India)": {"Male Voice": "en-IN-PrabhatNeural", "Female Voice": "en-IN-NeerjaNeural"},
            "Hindi (India)": {"Male Voice": "hi-IN-MadhurNeural", "Female Voice": "hi-IN-SwararaNeural"},
            "Spanish (Spain)": {"Male Voice": "es-ES-AlvaroNeural", "Female Voice": "es-ES-ElviraNeural"}
        }

# Dual-Row Input Choices Parameters Control Grid
col_lang, col_gender = st.columns(2)
with col_lang:
    lang_choice = st.selectbox("Select Target Language", list(st.session_state.live_voice_map.keys()))
with col_gender:
    gender_choice = st.selectbox("Select Vocal Profile Gender", ["Male Voice", "Female Voice"])

selected_voice = st.session_state.live_voice_map[lang_choice][gender_choice]
if not selected_voice:
    selected_voice = "en-US-JennyNeural" if "Female" in gender_choice else "en-US-ChristopherNeural"

st.markdown("<br>", unsafe_allow_html=True)

# Async core processing engine connector task wrapper
async def compile_neural_audio(text, voice_id):
    communicate = edge_tts.Communicate(text, voice_id)
    audio_buffer = io.BytesIO()
    async for chunk in communicate.stream():
        if chunk["type"] == "audio":
            audio_buffer.write(chunk["data"])
    audio_buffer.seek(0)
    return audio_buffer.read()

# 5. Synthesis Button Runtime Trigger Loop
if st.button("⚡ Synthesize & Render Track"):
    if not text_input.strip():
        st.error("Text input field cannot evaluate empty data scripts.")
    else:
        status_placeholder = st.empty()
        start_time = time.time()
        
        try:
            status_placeholder.markdown('<div class="timer-box">⏳ Initializing high-speed neural cloud pipelines... (0.0s)</div>', unsafe_allow_html=True)
            time.sleep(0.3)
            
            elapsed_time = time.time() - start_time
            status_placeholder.markdown(f'<div class="timer-box">✨ Rendering premium {gender_choice.lower()} track audio structures... ({elapsed_time:.1f}s)</div>', unsafe_allow_html=True)
            
            rendered_bytes = asyncio.run(compile_neural_audio(text_input, selected_voice))
            
            st.session_state.raw_bytes = rendered_bytes
            st.session_state.audio_base64 = base64.b64encode(rendered_bytes).decode()
            
            total_time = time.time() - start_time
            st.session_state.render_summary = f"🎉 Premium {lang_choice} {gender_choice} track rendered successfully in {total_time:.2f} seconds!"
            
            # (Duplicate rendering card message deleted here)
            status_placeholder.empty()
            
        except Exception as e:
            status_placeholder.empty()
            st.error(f"Cloud interface processing failure: {e}")

# 6. Persistent Media Control Output Panel
if st.session_state.audio_base64 is not None:
    # This single card now handles the display layout beautifully and prevents duplication stacking
    st.markdown(f'<div class="timer-box" style="border-style: solid; border-color: #10B981; color: #10B981;">{st.session_state.render_summary}</div>', unsafe_allow_html=True)
    st.markdown("### Master Audio Control Panel")
    
    integrated_studio_html = f"""
    <div style="background-color: #161B26; padding: 20px; border-radius: 12px; border: 1px solid #2D3748; margin-top: 15px; margin-bottom: 20px;">
        <audio id="voxai-core-player" controls style="width: 100%; border-radius: 8px;">
            <source src="data:audio/mp3;base64,{st.session_state.audio_base64}" type="audio/mp3">
        </audio>
    </div>
    """
    st.markdown(integrated_studio_html, unsafe_allow_html=True)
    
    st.download_button(
        label="📥 Export Master MP3 Asset", 
        data=st.session_state.raw_bytes, 
        file_name="voxai_neural_master.mp3", 
        mime="audio/mp3",
        use_container_width=True
    )
