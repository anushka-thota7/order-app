import streamlit as st
import base64
from fpdf import FPDF
import re

# ==========================
# PAGE CONFIGURATION
# ==========================
st.set_page_config(page_title="Restaurant Order System", page_icon="🍴", layout="wide")

# ==========================
# BACKGROUND + STYLES
# ==========================
def add_bg_with_styles(image_path):
    with open(image_path, "rb") as file:
        encoded_string = base64.b64encode(file.read()).decode()
    css = f"""
    <style>
    .stApp {{
        background-image: linear-gradient(rgba(0,0,0,0.45), rgba(0,0,0,0.45)),
                          url("data:image/png;base64,{encoded_string}");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }}
    [data-testid="stSidebar"] {{
        background-color: rgba(255,255,255,0.95);
        border-radius: 15px;
        padding: 20px;
        box-shadow: 0 0 15px rgba(0,0,0,0.25);
    }}
    .category-box {{
        background-color: rgba(255,255,255,0.9);
        border-radius: 18px;
        padding: 20px;
        margin-bottom: 25px;
        box-shadow: 0 6px 14px rgba(0,0,0,0.25);
        color: #111;
    }}
    .category-title {{
        font-size: 26px;
        font-weight: 900;
        margin-bottom: 15px;
        text-align: center;
        color: #e63946;
        text-shadow: 1px 1px #fff;
    }}
    /* 🌟 Sky-Blue Neon Subitem Styling (Now Equal Size to Categories) */
    label {{
        color: #00bfff !important;
        font-weight: 900 !important;
        font-size: 26px !important;   /* Equal to category title */
        text-shadow: 
            0 0 5px #00bfff,
            0 0 10px #00bfff,
            0 0 15px #00bfff,
            0 0 20px #80eaff;
        transition: 0.3s ease;
    }}
    label:hover {{
        color: #80eaff !important;
        text-shadow: 
            0 0 10px #33ccff,
            0 0 20px #33ccff,
            0 0 30px #80eaff,
            0 0 40px #b3ffff;
        transform: scale(1.05);
    }}
    div.stButton > button:first-child {{
        background-color: #ff4b4b;
        color: white;
        font-weight: bold;
        border: none;
        border-radius: 10px;
        padding: 10px 20px;
        transition: all 0.3s ease;
        box-shadow: 0 0 10px #ff4b4b;
    }}
    div.stButton > button:first-child:hover {{
        background-color: #ff6666;
        box-shadow: 0 0 20px #ff4b4b, 0 0 30px #ff6666;
        transform: scale(1.05);
    }}
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)

# ✅ Your background image path
add_bg_with_styles(r"C:\Users\anushka\Desktop\Screenshot 2026-01-03 174723.png")

# ==========================
# SESSION SETUP
# ==========================
if "show_orders" not in st.session_state:
    st.session_state.show_orders = False
if "show_popup" not in st.session_state:
    st.session_state.show_popup = False

# ==========================
# WELCOME SCREEN
# ==========================
if not st.session_state.show_orders:
    st.markdown(
        """
        <div style='text-align:center;margin-top:20%;'>
            <h1 style='color:white;font-size:50px;text-shadow:2px 2px #000;'>🍴 Welcome to Foodie's Restaurant!</h1>
            <p style='color:#fdfdfd;font-size:22px;'>Delicious food, fast service, and pure satisfaction.</p>
        </div>
        """,
        unsafe_allow_html=True
    )
    if st.button("🚀 Start Your Order", use_container_width=True):
        st.session_state.show_orders = True
        st.rerun()
    st.stop()

# ==========================
# MAIN ORDER PAGE
# ==========================
st.markdown("<h1 style='text-align:center;color:white;'>🍴 Foodie's Restaurant</h1>", unsafe_allow_html=True)
st.markdown("<h3 style='text-align:center;color:white;'>Select your favorite items below 👇</h3>", unsafe_allow_html=True)

menu = {
    "🍕 Pizzas": {"Margherita": 200, "Farmhouse": 280, "Paneer Tikka Pizza": 300, "Chicken Supreme": 350, "Veggie Delight": 250},
    "🍔 Burgers": {"Classic Veg Burger": 120, "Cheese Burst Burger": 150, "Crispy Chicken Burger": 180, "Double Patty Burger": 220},
    "🍝 Pasta": {"White Sauce Pasta": 200, "Red Sauce Pasta": 220, "Mix Sauce Pasta": 240},
    "🥤 Drinks": {"Cold Coffee": 80, "Mojito": 100, "Soft Drink": 60, "Iced Tea": 90},
    "🍰 Desserts": {"Chocolate Brownie": 150, "Cheesecake": 200, "Ice Cream": 120}
}

st.sidebar.header("🧾 Your Order Summary")

order = {}
for category, items in menu.items():
    st.markdown(f"<div class='category-box'><div class='category-title'>{category}</div>", unsafe_allow_html=True)
    cols = st.columns(2)
    for idx, (item, price) in enumerate(items.items()):
        with cols[idx % 2]:
            qty = st.number_input(f"{item} (₹{price})", min_value=0, max_value=10, step=1, key=item)
            if qty > 0:
                order[item] = (qty, price)
    st.markdown("</div>", unsafe_allow_html=True)

# ==========================
# HELPER
# ==========================
def clean_text(text):
    return re.sub(r'[^\w\s\-\']', '', text)

# ==========================
# ORDER SUMMARY + PDF
# ==========================
if order:
    st.sidebar.subheader("Items Selected:")
    total = 0
    for item, (qty, price) in order.items():
        subtotal = qty * price
        total += subtotal
        st.sidebar.write(f"{item} × {qty} = ₹{subtotal}")

    st.sidebar.markdown("---")
    st.sidebar.markdown(f"### 🧮 Total: ₹{total}")

    if st.sidebar.button("✅ Confirm Order"):
        st.session_state.show_popup = True
        st.balloons()
        st.snow()

        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", 'B', 18)
        pdf.set_text_color(230, 57, 70)
        pdf.cell(0, 10, "Foodie's Restaurant", ln=True, align="C")
        pdf.ln(5)
        pdf.set_font("Arial", '', 14)
        pdf.set_text_color(0, 102, 0)
        pdf.cell(0, 10, "Your order was placed successfully!", ln=True, align="C")
        pdf.ln(8)
        pdf.set_font("Arial", 'B', 16)
        pdf.cell(0, 10, "Order Receipt", ln=True, align="C")
        pdf.ln(10)
        for category, items in menu.items():
            cat_items = {k:v for k,v in items.items() if k in order}
            if cat_items:
                pdf.set_font("Arial", 'B', 14)
                pdf.set_text_color(0, 102, 204)
                pdf.cell(0, 10, clean_text(category), ln=True)
                pdf.set_font("Arial", '', 13)
                pdf.set_text_color(0, 0, 0)
                for item, price in cat_items.items():
                    qty = order[item][0]
                    pdf.cell(0, 8, f"{clean_text(item)} x {qty} = Rs.{qty*price}", ln=True)
                pdf.ln(2)
        pdf.ln(3)
        pdf.set_font("Arial", 'B', 14)
        pdf.set_text_color(230, 57, 70)
        pdf.cell(0, 10, f"Total: Rs.{total}", ln=True, align="R")

        pdf_bytes = pdf.output(dest="S").encode("latin1")
        st.download_button(
            label="📥 Download Receipt (PDF)",
            data=pdf_bytes,
            file_name="Foodie_Order_Receipt.pdf",
            mime="application/pdf"
        )

# ==========================
# POPUP + CLOSE HANDLER
# ==========================
if st.session_state.show_popup:
    if st.button("✖ Close"):
        st.session_state.clear()
        st.success("🧹 Order cleared! Returning to Welcome page...")
        st.rerun()
    else:
        st.markdown(
            "<div style='position:fixed;top:40%;left:50%;transform:translate(-50%,-50%);"
            "background-color:rgba(0,0,0,0.85);color:white;font-size:28px;font-weight:bold;"
            "padding:25px 30px;border-radius:15px;text-align:center;z-index:9999;"
            "box-shadow:0 0 10px #fff,0 0 20px #00bfff,0 0 30px #00bfff;'>"
            "🎉 Your order was placed successfully! Your food is on its way 🍔🥤"
            "</div>", unsafe_allow_html=True
        )

# ==========================
# FOOTER
# ==========================
st.markdown("---")
st.markdown("<p style='text-align:center;color:white;'>📍 Thank you for visiting Foodie’s Restaurant! ❤️</p>", unsafe_allow_html=True)
