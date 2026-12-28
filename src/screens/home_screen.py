import streamlit as st


from src.components.header import header_home
from src.ui.base_layout import style_base_layout,style_background_home

def home_screen():

    header_home()
    style_background_home()
    style_base_layout()
    
    col1, col2 =st.columns(2,gap="large")
    with col1:
        st.header("I'm Teacher")
        st.image("https://images.rawpixel.com/dark_image_png_800/cHJpdmF0ZS9sci9pbWFnZXMvd2Vic2l0ZS8yMDI1LTA4L3NyLWltYWdlLTAxMDgyNS1iYjEyLXMtMTMxMV8xLnBuZw.png?utm_source=chatgpt.com",width=120)
        if st.button("Teacher portal",type='primary',icon=':material/arrow_outward:',icon_position='right'):
            st.session_state['login_type']='teacher'
            st.rerun()

    with col2:
        st.header("I'm Student")
        st.image("https://w7.pngwing.com/pngs/919/932/png-transparent-flat-drawing-of-a-happy-student-studying-under-a-desk-lamp.png?utm_source=chatgpt.com",width=160)
        if st.button("Student portal",type='primary',icon=':material/arrow_outward:',icon_position='right'):
            st.session_state['login_type']='student'
            st.rerun()