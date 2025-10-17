import streamlit as st
import base64
import streamlit.components.v1 as components

st.set_page_config(layout="wide")
st.title("🖼️ Upload & Fullscreen Image Demo")

uploaded_file = st.file_uploader("Upload an image", type=["png", "jpg", "jpeg"])

if uploaded_file:
    # convert to base64 for inline HTML
    b64 = base64.b64encode(uploaded_file.read()).decode()
    img_src = f"data:image;base64,{b64}"

    html_code = f"""
    <style>
    body {{
        margin:0;
        display:flex;
        justify-content:center;
        align-items:center;
        background:#111;
        height:100vh;
    }}
    img.thumb {{
        width:300px;
        cursor:pointer;
        border:3px solid white;
    }}
    #lightbox {{
        display:none;
        position:fixed;
        top:0; left:0; width:100%; height:100%;
        background:rgba(0,0,0,0.9);
        justify-content:center; align-items:center;
        z-index:9999;
    }}
    #lightbox img {{
        max-width:90%; max-height:90%;
    }}
    #close {{
        position:absolute;
        top:20px;
        right:40px;
        color:white;
        font-size:40px;
        cursor:pointer;
    }}
    </style>

    <img src="{img_src}" class="thumb" onclick="openLightbox()">
    <div id="lightbox">
        <span id="close" onclick="closeLightbox()">&times;</span>
        <img src="{img_src}">
    </div>

    <script>
    function openLightbox(){{
        document.getElementById('lightbox').style.display='flex';
    }}
    function closeLightbox(){{
        document.getElementById('lightbox').style.display='none';
    }}
    document.addEventListener("keydown",(e)=>{{
        if(e.key==="Escape") closeLightbox();
    }});
    </script>
    """

    components.html(html_code, height=600)
else:
    st.info("Please upload an image to enable fullscreen view.")
