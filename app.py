import streamlit as st
import json
import os

DATA_PATH = "data/books.json"

st.set_page_config(
    page_title="Book Search",
    page_icon="📚",
    layout="wide"
)

# ================= CSS =================
st.markdown("""
<style>

/* ==========================
   BACKGROUND
========================== */

.stApp{
    background:#FFF5F7;
}

/* ==========================
   HEADER
========================== */

.title{
    font-size:42px;
    font-weight:700;
    color:#B23A48;
    margin-bottom:5px;
}

.subtitle{
    color:#7A5C66;
    font-size:17px;
    margin-bottom:25px;
}

/* ==========================
   SEARCH BOX
========================== */

.stTextInput input{
    background:#FFFFFF;
    border:1px solid #F0C9D4;
    border-radius:14px;
    padding:10px;
    color:#B23A48;
}

.stTextInput input:focus{
    border:2px solid #D14D72;
    box-shadow:0 0 8px rgba(209,77,114,.25);
}

/* ==========================
   CARD
========================== */

.card{
    background:#FFFFFF;
    border:1px solid #F3D5DD;
    border-radius:20px;
    padding:22px;
    box-shadow:0 8px 20px rgba(209,77,114,.08);
    transition:.3s ease;
    min-height:220px;
}

.card:hover{
    transform:translateY(-6px);
    box-shadow:0 15px 30px rgba(209,77,114,.15);
}

/* ==========================
   JUDUL BUKU
========================== */

.book{
    font-size:22px;
    font-weight:700;
    color:#B23A48;
    margin-bottom:15px;
}

/* ==========================
   PRICE
========================== */

.price{
    color:#5C8A64;
    font-size:18px;
    font-weight:bold;
}

/* ==========================
   INFO
========================== */

.info{
    color:#7A5C66;
    font-size:15px;
    margin-top:5px;
}

/* ==========================
   RATING
========================== */

.rating{
    color:#D4A017;
    font-weight:bold;
}

/* ==========================
   METRIC
========================== */

.metric{
    background:#FFFFFF;
    border-radius:18px;
    padding:20px;
    text-align:center;
    border:1px solid #F3D5DD;
    box-shadow:0 5px 15px rgba(209,77,114,.08);
}

.metric h2{
    color:#B23A48;
}

.metric p{
    color:#7A5C66;
}

/* ==========================
   BUTTON
========================== */

.stLinkButton>a{
    width:100%;
    background:#D14D72;
    color:white !important;
    border-radius:12px;
    border:none;
    padding:10px;
    font-weight:600;
    transition:.3s;
}

.stLinkButton>a:hover{
    background:#B23A48;
    color:white !important;
}

/* ==========================
   DIVIDER
========================== */

hr{
    border-color:#F3D5DD;
}

/* ==========================
   FOOTER
========================== */

.footer{
    color:#9A6A78;
    text-align:center;
    margin-top:35px;
    font-size:14px;
}

</style>
""", unsafe_allow_html=True)

# ================= LOAD =================

if not os.path.exists(DATA_PATH):
    st.error("books.json tidak ditemukan")
    st.stop()

with open(DATA_PATH,"r",encoding="utf-8") as f:
    data = json.load(f)

# ================= HEADER =================

st.markdown('<div class="title">📚 Book Search System</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Cari koleksi buku hasil Web Scraping menggunakan Scrapy.</div>', unsafe_allow_html=True)

# ================= METRICS =================

m1,m2,m3=st.columns(3)

with m1:
    st.markdown(f"""
    <div class="metric">
        <h2>{len(data)}</h2>
        <p>Total Buku</p>
    </div>
    """, unsafe_allow_html=True)

with m2:
    available=sum(
        1 for x in data
        if "In stock" in x.get("availability","")
    )

    st.markdown(f"""
    <div class="metric">
        <h2>{available}</h2>
        <p>Available</p>
    </div>
    """, unsafe_allow_html=True)

with m3:
    st.markdown("""
    <div class="metric">
        <h2>Scrapy</h2>
        <p>Data Source</p>
    </div>
    """, unsafe_allow_html=True)

st.write("")

# ================= SEARCH =================

query=st.text_input(
    "🔍 Cari Judul Buku",
    placeholder="Contoh: sharp objects..."
)

if query:
    books=[
        x for x in data
        if query.lower() in x["title"].lower()
    ]
else:
    books=data

st.write(f"**{len(books)} Buku Ditemukan**")

st.divider()

# ================= GRID =================

cols=st.columns(3)

for i,book in enumerate(books):

    with cols[i%3]:

        status=book.get("availability","")

        if "In stock" in status:
            badge="🟢 In Stock"
        else:
            badge="🔴 Out of Stock"

        st.markdown(f"""
        <div class="card">

        <div class="book">
        {book.get("title")}
        </div>

        <br>

        <div class="price">
        💰 {book.get("price")}
        </div>

        <br>

        <div class="info">
        ⭐ Rating : {book.get("rating")}
        </div>

        <div class="info">
        📦 {badge}
        </div>

        </div>
        """, unsafe_allow_html=True)

        st.link_button(
            "📖 Lihat Detail",
            book.get("link","#"),
            use_container_width=True
        )

st.markdown("""
<div class="footer">
Book Search System • Streamlit • Scrapy
</div>
""", unsafe_allow_html=True)