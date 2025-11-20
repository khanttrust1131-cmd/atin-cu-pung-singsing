import streamlit as st

# 1. Page Configuration
st.set_page_config(
    page_title="Atin Cu Pung Singsing",
    page_icon="💍",
    layout="centered"
)

# 2. Custom CSS for styling (Optional, but makes it look better)
st.markdown("""
    <style>
    .main {
        background-color: #FFF8F0;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
    }
    .stTabs [data-baseweb="tab"] {
        background-color: #ffffff;
        border-radius: 4px 4px 0px 0px;
        padding-top: 10px;
        padding-bottom: 10px;
    }
    .stTabs [data-baseweb="tab"][aria-selected="true"] {
        background-color: #FFD700;
        color: black;
    }
    h1 {
        color: #B45309;
        text-align: center;
        font-family: 'serif';
    }
    .lyrics-text {
        font-size: 20px;
        font-weight: bold;
        color: #1F2937;
        margin-bottom: 0px;
    }
    .translation-text {
        font-size: 16px;
        color: #6B7280;
        font-style: italic;
        margin-bottom: 20px;
    }
    </style>
""", unsafe_allow_html=True)

# 3. Data: Lyrics
lyrics_data = [
    {"kap": "Atin cu pung singsing", "tag": "Ako ay may singsing", "eng": "I have a ring"},
    {"kap": "Metung yang timpucan", "tag": "May batong makinang", "eng": "With a beautiful gem"},
    {"kap": "Amana que iti", "tag": "Minana ko ito", "eng": "I inherited it"},
    {"kap": "Quing indung ibatan", "tag": "Sa aking inay", "eng": "From my mother"},
    {"kap": "Sancan queng sininup", "tag": "Tinago kong pilit", "eng": "I kept it very well"},
    {"kap": "Queng metung a caban", "tag": "Sa isang kaban", "eng": "In a chest"},
    {"kap": "Mewala ya iti", "tag": "Nawala ito", "eng": "But it got lost"},
    {"kap": "E cu camalayan", "tag": "Di ko namalayan", "eng": "Without my knowing"},
]

verse2_data = [
    {"kap": "Ing sucal ning lub cu", "tag": "Ang sama ng loob ko", "eng": "The heartache I feel"},
    {"kap": "Susukdul king banua", "tag": "Ay abot sa langit", "eng": "Reaches up to the sky"},
    {"kap": "Mengurus cung gamat", "tag": "Nagkrus ako ng kamay", "eng": "I crossed my hands"},
    {"kap": "Babo ning lamesa", "tag": "Sa ibabaw ng mesa", "eng": "Upon the table"},
    {"kap": "Ninu mang manaquit", "tag": "Sino mang makakita", "eng": "Whoever finds it"},
    {"kap": "Quing singsing cung mana", "tag": "Sa singsing kong mana", "eng": "My inherited ring"},
    {"kap": "Calulung pusu cu", "tag": "Ang abang puso ko", "eng": "My poor heart"},
    {"kap": "Manginu ya caya", "tag": "Ay maglilingkod sa kanya", "eng": "Will serve them forever"},
]

# 4. Header
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    st.title("Atin Cu Pung Singsing")
    st.markdown("<div style='text-align: center; color: #888;'><i>The Mystery of the Lost Ring</i></div>", unsafe_allow_html=True)
    st.markdown("---")

# 5. Main Interface with Tabs
tab1, tab2, tab3 = st.tabs(["📖 The Lyrics", "🔍 Hidden Meaning", "🏛️ Cultural Notes"])

with tab1:
    st.header("Interactive Lyrics")
    
    # Language Selector
    lang_mode = st.radio("Select Translation:", ["English", "Tagalog"], horizontal=True)
    
    st.divider()
    
    col_a, col_b = st.columns(2)
    
    with col_a:
        st.subheader("Stanza 1")
        for line in lyrics_data:
            translation = line['eng'] if lang_mode == "English" else line['tag']
            st.markdown(f"""
            <div class='lyrics-text'>{line['kap']}</div>
            <div class='translation-text'>{translation}</div>
            """, unsafe_allow_html=True)
            
    with col_b:
        st.subheader("Stanza 2")
        for line in verse2_data:
            translation = line['eng'] if lang_mode == "English" else line['tag']
            st.markdown(f"""
            <div class='lyrics-text'>{line['kap']}</div>
            <div class='translation-text'>{translation}</div>
            """, unsafe_allow_html=True)

with tab2:
    st.header("Symbolism")
    
    st.info("💡 **Core Metaphor:** While literally about jewelry, the 'Ring' represents the lost **Culture, History, or Soul** of the Kapampangan people.")
    
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("### 👵 The Inheritance")
        st.write("The ring was inherited from the mother (*Indung Ibatan*). This reinforces the idea of a birthright or ancestral legacy that must be guarded.")
    
    with c2:
        st.markdown("### 🛐 The Vow")
        st.write("The singer promises to serve (*Manginu ya caya*) whoever finds it. This extreme promise highlights that regaining one's heritage is worth more than personal freedom.")

with tab3:
    st.header("Cultural Context")
    st.success("This song is a **Basultu**, a genre of Kapampangan folk music characterized by verse-like storytelling.")
    
    st.markdown("""
    * **Origin:** Pampanga, Philippines
    * **Composer:** Unknown (Oral Tradition)
    * **Significance:** Often considered the unofficial anthem of the Pampanga province.
    """)
    
    st.image("https://upload.wikimedia.org/wikipedia/commons/thumb/5/5c/Ph_locator_pampanga_fernando.png/250px-Ph_locator_pampanga_fernando.png", caption="Map of Pampanga")

# Footer
st.markdown("---")
st.caption("Created with Python & Streamlit | A tribute to Kapampangan Culture")