
import streamlit as st

# ==========================================
# PAGE CONFIGURATION
# ==========================================
st.set_page_config(
    page_title="FreshSynk Marketplace",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# SIMPLE LOGIN SYSTEM
# ==========================================
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.user_type = ""
    st.session_state.user_name = ""

if not st.session_state.logged_in:

    st.markdown("""
    <div style='text-align:center;padding:20px'>
        <h1 style='color:#1B4332;'>🌾 FreshSynk</h1>
        <h3>Connecting Farmers and Buyers Across Africa</h3>
    </div>
    """, unsafe_allow_html=True)

    role = st.radio(
        "Sign in as:",
        ["🚜 Farmer", "🏢 Buyer"],
        horizontal=True
    )

    name = st.text_input("Full Name")
    email = st.text_input("Email Address")

    if st.button("Sign In"):

        if name and email:
            st.session_state.logged_in = True
            st.session_state.user_type = role
            st.session_state.user_name = name
            st.rerun()
        else:
            st.error("Please enter your name and email.")

    st.stop()


# ==========================================
# CUSTOM CSS
# ==========================================
st.markdown("""
<style>
.main-title {
    font-size: 42px;
    font-weight: 700;
    color: #1B4332;
    margin-bottom: 5px;
}

.sub-title {
    font-size: 18px;
    color: #495057;
    margin-bottom: 25px;
}

.section-header {
    font-size: 24px;
    font-weight: bold;
    color: #1B4332;
    border-bottom: 3px solid #74C69D;
    padding-bottom: 8px;
    margin-top: 20px;
}

.card {
    background-color: #F8F9FA;
    padding: 18px;
    border-radius: 12px;
    border-left: 6px solid #2D6A4F;
    margin-bottom: 15px;
    color: #212529;
}

.metric-box {
    background-color: #D8F3DC;
    padding: 18px;
    border-radius: 10px;
    text-align: center;
    font-weight: bold;
    color: #1B4332;
    font-size: 18px;
}

.hero-banner {
    background: linear-gradient(to right, #2D6A4F, #40916C);
    padding: 25px;
    border-radius: 15px;
    color: white;
    margin-bottom: 25px;
}

.stButton > button {
    background-color: #2D6A4F;
    color: white;
    border-radius: 8px;
    border: none;
    padding: 10px 20px;
}

.stButton > button:hover {
    background-color: #1B4332;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# SIDEBAR
# ==========================================
st.sidebar.image(
    "https://images.unsplash.com/photo-1625246333195-78d9c38ad449?auto=format&fit=crop&w=300&q=80",
    width=100,
)

st.sidebar.markdown("## 🌾 FreshSynk Hub")
st.sidebar.markdown(
    "Digitally connecting Nigerian farmers, cooperatives and agribusinesses to premium buyers across Africa."
)

menu = st.sidebar.radio(
    "Navigate Marketplace Sections:",
    [
        "📊 Dashboard Overview",
        "🛒 Produce Catalogue",
        "📦 Post-Harvest Advice Portal",
        "🤝 Commercial Buyer Matchmaking",
    ],
)

# ==========================================
# DASHBOARD
# ==========================================
if menu == "📊 Dashboard Overview":

    st.markdown(
        '<p class="main-title">🌾 FreshSynk Digital Marketplace</p>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<p class="sub-title">Empowering Nigerian farmers with direct market access and smart agricultural commerce.</p>',
        unsafe_allow_html=True,
    )

    st.markdown("""
    <div class="hero-banner">
    <h2>Connecting Farms to Markets</h2>
    <p>
    FreshSynk is a digital agricultural marketplace that helps farmers
    connect directly with retailers, processors and export buyers.
    </p>
    </div>
    """, unsafe_allow_html=True)

    st.image(
        "https://images.pexels.com/photos/2252584/pexels-photo-2252584.jpeg",
        caption="Empowering Farmers Through Digital Market Access",
        use_container_width=True,
    )

    st.markdown(
        '<p class="section-header">Platform Ecosystem Performance</p>',
        unsafe_allow_html=True,
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            '<div class="metric-box">🌾 1,240+ Active Farmers</div>',
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            '<div class="metric-box">🏢 84 Agro-Processors & Retailers</div>',
            unsafe_allow_html=True,
        )

    with col3:
        st.markdown(
            '<div class="metric-box">🇳🇬 18 States Connected</div>',
            unsafe_allow_html=True,
        )

# ==========================================
# PRODUCE CATALOGUE
# ==========================================
elif menu == "🛒 Produce Catalogue":

    st.markdown(
        '<p class="main-title">🍅 Fresh Produce Catalogue</p>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<p class="sub-title">Browse verified produce currently available for direct purchase.</p>',
        unsafe_allow_html=True,
    )

    search_query = st.text_input(
        "🔍 Search produce name (e.g. Tomatoes, Maize)..."
    )

    col1, col2 = st.columns(2)

    with col1:
        st.image(
            "https://images.pexels.com/photos/533280/pexels-photo-533280.jpeg",
            caption="Fresh Plum Tomatoes",
            use_container_width=True,
        )

        st.markdown("""
        <div class="card">
        <h4>Plum Tomatoes (Fresh Harvest)</h4>
        <p><strong>📍 Location:</strong> Kano/Kaduna Supply Line</p>
        <p><strong>📦 Quantity:</strong> 45 Crates Available</p>
        <p><strong>🏷️ Price:</strong> ₦24,000 per Crate</p>
        <p><strong>✓ Grade:</strong> Grade-A Sizing</p>
        </div>
        """, unsafe_allow_html=True)

        if st.button("Purchase Tomatoes"):
            st.success(
                "Order request dispatched to farmer registry."
            )

    with col2:
        st.image(
            "https://images.unsplash.com/photo-1625246333195-78d9c38ad449?auto=format&fit=crop&w=700&q=80",
            caption="Premium White Maize",
            use_container_width=True,
        )

        st.markdown("""
        <div class="card">
        <h4>White Maize Grains</h4>
        <p><strong>📍 Location:</strong> Niger State Farm Cluster</p>
        <p><strong>📦 Quantity:</strong> 12 Metric Tons</p>
        <p><strong>🏷️ Price:</strong> ₦480,000 per Ton</p>
        <p><strong>ℹ️ Moisture:</strong> 13.2%</p>
        </div>
        """, unsafe_allow_html=True)

        if st.button("Purchase Maize"):
            st.success(
                "Order request dispatched to farmer registry."
            )

# ==========================================
# POST HARVEST PORTAL
# ==========================================
elif menu == "📦 Post-Harvest Advice Portal":

    st.markdown(
        '<p class="main-title">📦 Produce Packaging & Standardization Advice</p>',
        unsafe_allow_html=True,
    )

    produce = st.selectbox(
        "Select Produce Category",
        [
            "Grains & Cereals",
            "Perishables & Vegetables",
            "Tubers",
        ],
    )

    if produce == "Grains & Cereals":
        st.info(
            "Agro-processors reject grains with high moisture content."
        )

        st.markdown("""
        <div class="card">
        <h4>🌾 Grain Requirements</h4>
        <ul>
        <li>Moisture level: 12% - 14%</li>
        <li>Remove chaff and broken grains.</li>
        <li>Use clean 50kg polypropylene bags.</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)

    elif produce == "Perishables & Vegetables":
        st.info(
            "Supermarkets pay premium prices for properly sorted produce."
        )

        st.markdown("""
        <div class="card">
        <h4>🍅 Vegetable Standards</h4>
        <ul>
        <li>Sort by size.</li>
        <li>Separate by ripeness.</li>
        <li>Use ventilated plastic crates.</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)

    else:
        st.markdown("""
        <div class="card">
        <h4>🍠 Root Crop Standards</h4>
        <ul>
        <li>Brush off excess soil.</li>
        <li>Remove damaged tubers.</li>
        <li>Store in dry conditions.</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)

# ==========================================
# BUYER MATCHMAKING
# ==========================================
elif menu == "🤝 Commercial Buyer Matchmaking":

    st.markdown(
        '<p class="main-title">🤝 Direct Off-taker Connectivity Matrix</p>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<p class="sub-title">Connecting producers with commercial buyers.</p>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<p class="section-header">Active Off-Taker Channels</p>',
        unsafe_allow_html=True,
    )

    b1, b2, b3 = st.columns(3)

    with b1:
        st.subheader("🏢 Retail Channels")
        st.caption(
            "Premium vegetables and fruits."
        )
        st.progress(85)

    with b2:
        st.subheader("🏭 Agro-Processors")
        st.caption(
            "Large-volume grain demand."
        )
        st.progress(95)

    with b3:
        st.subheader("🌍 Export Hubs")
        st.caption(
            "International quality requirements."
        )
        st.progress(40)

    st.markdown("---")

    st.subheader("📞 Register as an Off-Taker")

    buyer_name = st.text_input(
        "Company / Processing Plant Name"
    )

    buyer_tier = st.selectbox(
        "Target Sourcing Tier",
        [
            "Retail/Supermarket",
            "Catering Fleet",
            "Industrial Food Processing Plant",
            "Export Hub Representative",
        ],
    )

    if st.button("Register Demand Pipeline"):
        if buyer_name:
            st.success(
                f"Demand parameters registered for {buyer_name} under the {buyer_tier} track."
            )
        else:
            st.error(
                "Please enter a company name."
            )
