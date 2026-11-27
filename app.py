<<<<<<< HEAD
"""
STEP 3: The Streamlit app  (run AFTER train_model.py)
Usage:  streamlit run app.py
"""
import joblib
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Laptop Price Oracle", page_icon="💻", layout="wide")

# ---------- Custom CSS (the "beautiful" part) ----------
st.markdown(
    """
    <style>
    .stApp {background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);}
    h1, h2, h3, p, label, .stMarkdown, .stCaption {color: #f5f5f5 !important;}
    .hero {text-align:center; padding: 10px 0 0 0;}
    .hero h1 {font-size: 3rem; margin-bottom: 0;
        background: linear-gradient(90deg,#ff9a9e,#fad0c4,#a18cd1,#8ec5fc);
        -webkit-background-clip: text; -webkit-text-fill-color: transparent;}
    .price-card {background: rgba(255,255,255,0.08); border: 1px solid rgba(255,255,255,0.25);
        border-radius: 24px; padding: 30px; text-align:center; backdrop-filter: blur(10px);}
    .price-card .big {font-size: 3.4rem; font-weight: 800; color: #7CFFCB;}
    .joke {font-size: 1.15rem; font-style: italic; color: #ffd6a5;}
    .stButton>button {width:100%; border-radius: 30px; font-size: 1.2rem; font-weight:700;
        background: linear-gradient(90deg,#ff512f,#dd2476); color:white; border:none; padding: 0.7rem;}
    .stButton>button:hover {transform: scale(1.03); transition: 0.2s;}
    </style>
    """,
    unsafe_allow_html=True,
)


# ---------- Load model ----------
@st.cache_resource
def load():
    return joblib.load("model.pkl")


try:
    bundle = load()
except FileNotFoundError:
    st.error("model.pkl not found 😱 Run `python train_model.py` first, then refresh!")
    st.stop()

model, opts = bundle["model"], bundle["options"]

# ---------- Header ----------
st.markdown(
    """<div class="hero"><h1>💻 Laptop Price Oracle 🔮</h1>
    <p>Pick the specs. The Oracle judges your wallet. No refunds. 🫣</p></div>""",
    unsafe_allow_html=True,
)

m1, m2, m3 = st.columns(3)
m1.metric("🧠 Accuracy (R²)", f"{bundle['r2']:.2f}")
m2.metric("🎯 Avg. mistake", f"± €{bundle['mae']:.0f}")
m3.metric("📚 Laptops studied", f"{bundle['rows']}")
st.divider()

# ---------- Inputs ----------
left, right = st.columns(2)
with left:
    st.subheader("🏷️ The Basics")
    company = st.selectbox("Brand", opts["Company"])
    type_name = st.selectbox("Type", opts["TypeName"])
    os_ = st.selectbox("Operating System", opts["OS"])
    ram = st.select_slider("RAM (GB)", [2, 4, 6, 8, 12, 16, 24, 32, 64], value=8)
    weight = st.slider("Weight (kg) ⚖️", 0.7, 4.5, 1.8, 0.05)
    cpu = st.selectbox("Processor", opts["Cpu_brand"])
    gpu = st.selectbox("Graphics Card", opts["Gpu_brand"])

with right:
    st.subheader("🖥️ Screen & Storage")
    inches = st.slider("Screen size (inches)", 10.0, 18.4, 15.6, 0.1)
    resolution = st.selectbox(
        "Resolution",
        ["1366x768", "1600x900", "1920x1080", "2560x1440", "2880x1800", "3200x1800", "3840x2160"],
        index=2,
    )
    touch = st.toggle("Touchscreen 👆 (greasy fingerprints included)")
    ips = st.toggle("IPS panel 🌈 (nicer colours)", value=True)
    ssd = st.select_slider("SSD (GB) ⚡", [0, 8, 16, 32, 64, 128, 256, 512, 1024, 2048], value=256)
    hdd = st.select_slider("HDD (GB) 🐢", [0, 500, 1000, 2000], value=0)

st.write("")
go = st.button("🔮 Reveal the Price!")


# ---------- Predict ----------
def roast(price: float) -> str:
    if price < 400:
        return "🥔 This laptop runs on hopes and a potato battery."
    if price < 700:
        return "🎓 Perfect for students, Netflix and 47 Chrome tabs."
    if price < 1100:
        return "💼 Solid choice! Your boss will pretend not to be jealous."
    if price < 1700:
        return "🚀 Fancy! Your wallet just whispered 'please stop'."
    if price < 2500:
        return "👑 A king/queen among laptops. Rent is optional."
    return "🏦 Sell a kidney. Maybe two. It's worth it (it isn't)."


if go:
    w, h = map(int, resolution.split("x"))
    ppi = round(((w**2 + h**2) ** 0.5) / inches, 2)
    row = pd.DataFrame(
        [
            {
                "Company": company, "TypeName": type_name, "Cpu_brand": cpu,
                "Gpu_brand": gpu, "OS": os_, "Ram": ram, "Weight": weight,
                "Touchscreen": int(touch), "IPS": int(ips), "ppi": ppi,
                "HDD": hdd, "SSD": ssd,
            }
        ]
    )
    with st.spinner("Consulting the laptop spirits... 👻"):
        price = float(np.exp(model.predict(row)[0]))
    st.balloons()
    st.markdown(
        f"""<div class="price-card"><p>The Oracle says:</p>
        <div class="big">€ {price:,.0f}</div>
        <p>≈ ₹ {price * 90:,.0f} (rough, don't haggle with me)</p>
        <p class="joke">{roast(price)}</p></div>""",
        unsafe_allow_html=True,
    )
    st.caption(f"Typical error of this model: about ± €{bundle['mae']:.0f}. Even oracles make mistakes. 🙈")
    
=======
"""
STEP 3: The Streamlit app  (run AFTER train_model.py)
Usage:  streamlit run app.py
"""
import joblib
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Laptop Price Oracle", page_icon="💻", layout="wide")

# ---------- Custom CSS (the "beautiful" part) ----------
st.markdown(
    """
    <style>
    .stApp {background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);}
    h1, h2, h3, p, label, .stMarkdown, .stCaption {color: #f5f5f5 !important;}
    .hero {text-align:center; padding: 10px 0 0 0;}
    .hero h1 {font-size: 3rem; margin-bottom: 0;
        background: linear-gradient(90deg,#ff9a9e,#fad0c4,#a18cd1,#8ec5fc);
        -webkit-background-clip: text; -webkit-text-fill-color: transparent;}
    .price-card {background: rgba(255,255,255,0.08); border: 1px solid rgba(255,255,255,0.25);
        border-radius: 24px; padding: 30px; text-align:center; backdrop-filter: blur(10px);}
    .price-card .big {font-size: 3.4rem; font-weight: 800; color: #7CFFCB;}
    .joke {font-size: 1.15rem; font-style: italic; color: #ffd6a5;}
    .stButton>button {width:100%; border-radius: 30px; font-size: 1.2rem; font-weight:700;
        background: linear-gradient(90deg,#ff512f,#dd2476); color:white; border:none; padding: 0.7rem;}
    .stButton>button:hover {transform: scale(1.03); transition: 0.2s;}
    </style>
    """,
    unsafe_allow_html=True,
)


# ---------- Load model ----------
@st.cache_resource
def load():
    return joblib.load("model.pkl")


try:
    bundle = load()
except FileNotFoundError:
    st.error("model.pkl not found 😱 Run `python train_model.py` first, then refresh!")
    st.stop()

model, opts = bundle["model"], bundle["options"]

# ---------- Header ----------
st.markdown(
    """<div class="hero"><h1>💻 Laptop Price Oracle 🔮</h1>
    <p>Pick the specs. The Oracle judges your wallet. No refunds. 🫣</p></div>""",
    unsafe_allow_html=True,
)

m1, m2, m3 = st.columns(3)
m1.metric("🧠 Accuracy (R²)", f"{bundle['r2']:.2f}")
m2.metric("🎯 Avg. mistake", f"± €{bundle['mae']:.0f}")
m3.metric("📚 Laptops studied", f"{bundle['rows']}")
st.divider()

# ---------- Inputs ----------
left, right = st.columns(2)
with left:
    st.subheader("🏷️ The Basics")
    company = st.selectbox("Brand", opts["Company"])
    type_name = st.selectbox("Type", opts["TypeName"])
    os_ = st.selectbox("Operating System", opts["OS"])
    ram = st.select_slider("RAM (GB)", [2, 4, 6, 8, 12, 16, 24, 32, 64], value=8)
    weight = st.slider("Weight (kg) ⚖️", 0.7, 4.5, 1.8, 0.05)
    cpu = st.selectbox("Processor", opts["Cpu_brand"])
    gpu = st.selectbox("Graphics Card", opts["Gpu_brand"])

with right:
    st.subheader("🖥️ Screen & Storage")
    inches = st.slider("Screen size (inches)", 10.0, 18.4, 15.6, 0.1)
    resolution = st.selectbox(
        "Resolution",
        ["1366x768", "1600x900", "1920x1080", "2560x1440", "2880x1800", "3200x1800", "3840x2160"],
        index=2,
    )
    touch = st.toggle("Touchscreen 👆 (greasy fingerprints included)")
    ips = st.toggle("IPS panel 🌈 (nicer colours)", value=True)
    ssd = st.select_slider("SSD (GB) ⚡", [0, 8, 16, 32, 64, 128, 256, 512, 1024, 2048], value=256)
    hdd = st.select_slider("HDD (GB) 🐢", [0, 500, 1000, 2000], value=0)

st.write("")
go = st.button("🔮 Reveal the Price!")


# ---------- Predict ----------
def roast(price: float) -> str:
    if price < 400:
        return "🥔 This laptop runs on hopes and a potato battery."
    if price < 700:
        return "🎓 Perfect for students, Netflix and 47 Chrome tabs."
    if price < 1100:
        return "💼 Solid choice! Your boss will pretend not to be jealous."
    if price < 1700:
        return "🚀 Fancy! Your wallet just whispered 'please stop'."
    if price < 2500:
        return "👑 A king/queen among laptops. Rent is optional."
    return "🏦 Sell a kidney. Maybe two. It's worth it (it isn't)."


if go:
    w, h = map(int, resolution.split("x"))
    ppi = round(((w**2 + h**2) ** 0.5) / inches, 2)
    row = pd.DataFrame(
        [
            {
                "Company": company, "TypeName": type_name, "Cpu_brand": cpu,
                "Gpu_brand": gpu, "OS": os_, "Ram": ram, "Weight": weight,
                "Touchscreen": int(touch), "IPS": int(ips), "ppi": ppi,
                "HDD": hdd, "SSD": ssd,
            }
        ]
    )
    with st.spinner("Consulting the laptop spirits... 👻"):
        price = float(np.exp(model.predict(row)[0]))
    st.balloons()
    st.markdown(
        f"""<div class="price-card"><p>The Oracle says:</p>
        <div class="big">€ {price:,.0f}</div>
        <p>≈ ₹ {price * 90:,.0f} (rough, don't haggle with me)</p>
        <p class="joke">{roast(price)}</p></div>""",
        unsafe_allow_html=True,
    )
    st.caption(f"Typical error of this model: about ± €{bundle['mae']:.0f}. Even oracles make mistakes. 🙈")
>>>>>>> 8327306f5d4f6f540319d1216fb002d6ecc38c93
