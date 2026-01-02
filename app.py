
import streamlit as st
import datetime
import urllib.parse

# Page Config
st.set_page_config(
    page_title="เวรประจำวัน (Daily Duty)",
    page_icon="👮‍♂️",
    layout="centered"
)

# Custom CSS for "Beautiful" UI
# Custom CSS for "Cyber" UI
st.markdown("""
<style>
    /* Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Sarabun:wght@300;400;700&family=Orbitron:wght@500;700&display=swap');
    
    /* Global Styles */
    .stApp {
        background-color: #050510;
        background-image: 
            radial-gradient(circle at 10% 20%, rgba(0, 242, 255, 0.1) 0%, transparent 20%),
            radial-gradient(circle at 90% 80%, rgba(255, 0, 255, 0.1) 0%, transparent 20%);
        font-family: 'Sarabun', sans-serif;
    }
    
    h1, h2, h3, h4, h5, h6 {
        color: #e0e0e0 !important;
        font-family: 'Orbitron', sans-serif; /* Cyber font for headers */
        letter-spacing: 1px;
    }
    
    p, label, .stMarkdown {
        color: #b0b0b0 !important;
    }
    
    /* Header Box - Cyber Style */
    .header-box {
        background: linear-gradient(90deg, rgba(0,20,40,0.9) 0%, rgba(0,0,0,0.9) 100%);
        border: 1px solid #00f2ff;
        box-shadow: 0 0 15px rgba(0, 242, 255, 0.3);
        padding: 30px;
        border-radius: 10px;
        text-align: center;
        margin-bottom: 25px;
        position: relative;
        overflow: hidden;
    }
    
    .header-box::before {
        content: "";
        position: absolute;
        top: 0; left: 0; width: 100%; height: 2px;
        background: linear-gradient(90deg, transparent, #00f2ff, transparent);
        animation: scanline 3s infinite linear;
    }
    
    @keyframes scanline {
        0% { transform: translateX(-100%); }
        100% { transform: translateX(100%); }
    }
    
    .header-box h1 {
        text-shadow: 0 0 10px rgba(0, 242, 255, 0.8);
    }
    
    /* Containers */
    div[data-testid="stVerticalBlock"] > div[style*="flex-direction: column;"] > div[data-testid="stStack"] {
        background: rgba(20, 25, 40, 0.7);
        border: 1px solid rgba(0, 242, 255, 0.1);
        border-radius: 10px;
        padding: 15px;
        backdrop-filter: blur(5px);
    }
    
    /* Inputs */
    .stSelectbox div[data-baseweb="select"] > div {
        background-color: #1a1f2e !important;
        color: #00f2ff !important;
        border: 1px solid #334155 !important;
    }
    
    .stDateInput input {
        background-color: #1a1f2e !important;
        color: #00f2ff !important;
        border: 1px solid #334155 !important;
    }
    
    /* Buttons */
    .stButton>button {
        background: linear-gradient(45deg, #00dbde 0%, #fc00ff 100%);
        color: white !important;
        border: none;
        border-radius: 5px;
        font-family: 'Orbitron', sans-serif;
        text-transform: uppercase;
        letter-spacing: 1px;
        transition: all 0.3s;
        box-shadow: 0 0 10px rgba(0, 219, 222, 0.5);
    }
    
    .stButton>button:hover {
        transform: scale(1.02);
        box-shadow: 0 0 20px rgba(252, 0, 255, 0.7);
    }
    
    /* Text Area */
    .stTextArea textarea {
        background-color: #0a0e17 !important;
        color: #00ff00 !important; /* Matrix Green text */
        border: 1px solid #333 !important;
        font-family: monospace;
    }
    
    /* Footer */
    .footer-text {
        text-align: center;
        color: #555;
        font-size: 0.8rem;
        margin-top: 30px;
        font-family: 'Orbitron', sans-serif;
    }

</style>
""", unsafe_allow_html=True)

# Helper Function
def input_with_fallback(label, options, key):
    # Add an icon to label
    st.markdown(f"**{label}**")
    selected = st.selectbox("เลือกรายชื่อ", options + ["✏️ ระบุเอง..."], key=key, label_visibility="collapsed")
    if selected == "✏️ ระบุเอง...":
        return st.text_input(f"ระบุชื่อสำหรับ {label}", "", placeholder="พิมพ์ชื่อ ยศ เบอร์โทร...")
    return selected

# Data Lists (Updated)
list_director = [
    "พ.ต.ท.สมชาย ธัญญเจริญ(081-9431456)",
    "พ.ต.ท.เฉลิมศักดิ์ ประเมนาโพธิ์(081-9441842)",
    "พ.ต.ท.บุญถิ่น พุ่มอ่ำ(094-9979653)",
    "พ.ต.ท.พุทธิชาติ บรรสุทธี(088-5429633)",
    "พ.ต.ท.พงษ์ศธร กิ่มเพ็ชร(0924938362)"
]
list_inquiry = [
    "พ.ต.ท.ทวีศักดิ์ ทองชะนะ(081-9159141)",
    "ร.ต.อ.สมเจตต์ นุชนารถ(086-0188108)",
    "พ.ต.ท.วสันต์ อุบลบาน(087-7949323)",
    "ร.ต.ท.บุญญวัฒ หงษ์เวียงจันทร์(062-5634123)"
]
list_officer_20 = [
    "ร.ต.ต.ทองหล่อ ทองมาก(098-5264001)",
    "ร.ต.ต.ไกรวุฒิ นามวาท – (093-1260915)",
    "ร.ต.ต.อำนาจ ขันทสิกรรม(089-7453730)"
]
list_investigation = [
    "ร.ต.ต.สุทัศน์ ทองเหม (081-8564818)\nด.ต.กิติพงษ์ มอญเพชร (089-2574477)",
    "ร.ต.ท.สมถวิล ชูเสน(062-5683113)\nส.ต.อ.วัชรากร คชภูมิ(082-3573924)",
    "ร.ต.อ.สุพร ใยเพ็ชร(085-2949005)\nจ.ส.ต.พงศธร โชติการย์กุล(088-4599171)"
]
list_patrol_sergeant = [
    "ส.ต.ท.คฑาวุธ สว่างศรี(092-3340933)",
    "ส.ต.ท.ธีรพัฒน์ จินดา(098-7678256)",
    "ส.ต.ต.ปณัฐพงษ์ ตะโกใหญ่(0925814407)",
    "ร.ต.อ.รัฐวิชญ์ สินนวินวัฒน์(092-9198393)",
    "ส.ต.ต.นราธิป วรรณโชติ (061-2137019)",
    "ด.ต.วินัย ระโหฐาน(064-6969420)"
]
list_radio = [
    "ร.ต.อ.รัฐวิชญ์ สินนวินวัฒน์(092-9198393)",
    "ด.ต.ธนวัฏ ดวงสอาด(085-2916605)",
    "ด.ต.ประยูร จุลนันท์(062-4292626)"
]
list_daily_driver = [
    "ร.ต.ท.สุพจน์ อโกนันท์(092-2808544)",
    "ส.ต.ท.วรวิทย์ มณีอินทร์(098-3796736)",
    "ส.ต.ท.ชานนท์ โพธิ์สุวรรณ(083-4556159)",
    "ส.ต.ต.พรพจน์ จันทร(098-3833541)"
]

# --- Main UI ---
st.markdown("""
    <div class="header-box">
        <h1>👮‍♂️ ระบบรายงานเวรประจำวัน</h1>
        <p>สภ.หนองหญ้าไซ ภ.จว.สุพรรณบุรี</p>
    </div>
""", unsafe_allow_html=True)

# 1. Date Selection
with st.container(border=True):
    st.markdown("### 📅 ข้อมูลวันที่")
    report_date = st.date_input("เลือกวันที่รายงาน", datetime.date.today())

# 2. Officer inputs
with st.container(border=True):
    st.markdown("### 📋 รายชื่อเจ้าหน้าที่เวร")
    
    col1, col2 = st.columns(2)
    
    with col1:
        p1 = input_with_fallback("1. เวรอำนวยการ", list_director, "p1")
        p3 = input_with_fallback("3. ร้อยเวร (20)", list_officer_20, "p3")
        p5 = input_with_fallback("5. สายตรวจรถยนต์", list_patrol_sergeant, "p5")
        p7 = input_with_fallback("7. สิบเวร", list_patrol_sergeant, "p7")
        p9 = input_with_fallback("9. พลขับ", list_daily_driver, "p9")

    with col2:
        p2 = input_with_fallback("2. ร้อยเวรสอบสวน", list_inquiry, "p2")
        p4 = input_with_fallback("4. เวรสืบสวน", list_investigation, "p4")
        p6 = input_with_fallback("6. เวรวิทยุ", list_radio, "p6")
        p8 = input_with_fallback("8. ประจำวัน", list_daily_driver, "p8")

# Generate Text
thai_months = ["มกราคม", "กุมภาพันธ์", "มีนาคม", "เมษายน", "พฤษภาคม", "มิถุนายน", "กรกฎาคม", "สิงหาคม", "กันยายน", "ตุลาคม", "พฤศจิกายน", "ธันวาคม"]
date_full = f"{report_date.day} {thai_months[report_date.month-1]} {report_date.year+543}"

message_content = f"""สภ.หนองหญ้าไซ ภ.จว.สุพรรณบุรี
เวรประจำวันที่ {date_full}

1.เวรอำนวยการ - {p1}
2.ร้อยเวรสอบสวน - {p2}
3.ร้อยเวร (20) - {p3}
4.เวรสืบสวน - {p4}
5.สายตรวจรถยนต์ - {p5}
6.เวรวิทยุ - {p6}
7.สิบเวร - {p7}
8.ประจำวัน - {p8}
9.พลขับ - {p9}"""

# 3. Preview Section
with st.container(border=True):
    st.markdown("### 📱 ตัวอย่างข้อความ (Preview)")
    st.text_area("ตรวจสอบและแก้ไขข้อความได้ที่นี่", message_content, height=250)
    
    st.markdown("---")
    
    c_btn1, c_btn2 = st.columns(2)
    with c_btn1:
        if st.button("📋 คัดลอกข้อความ", use_container_width=True):
            st.code(message_content, language="text")
            st.toast("คัดลอกเรียบร้อย!")

    with c_btn2:
        encoded_msg = urllib.parse.quote(message_content)
        line_link = f"https://line.me/R/msg/text/?{encoded_msg}"
        st.link_button("🚀 เปิดแอป LINE เพื่อส่ง", line_link, type="primary", use_container_width=True)

st.markdown("""
<style>
.footer-text {
    text-align: center;
    color: #999;
    font-size: 0.8rem;
    margin-top: 30px;
    margin-bottom: 20px;
}
</style>
<div class="footer-text">Developed for Police Station Usage</div>
""", unsafe_allow_html=True)
