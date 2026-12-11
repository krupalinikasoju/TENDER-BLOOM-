import streamlit as st
import pandas as pd
from datetime import date

st.set_page_config(page_title="TENDER BLOOM", page_icon="🌱", layout="wide")

st.markdown("""
<style>
.stApp { background: #F7F8F6; }
h1, h2, h3 { color: #172B3A; }
[data-testid="stSidebar"] { background: #172B3A; }
[data-testid="stSidebar"] * { color: white; }
div.stButton > button {
    background: #287A61; color: white; border-radius: 8px; border: none;
}
div.stButton > button:hover { background: #1D5D49; color: white; }
div[data-testid="stMetric"] {
    background: white; padding: 18px; border-radius: 10px;
    border: 1px solid #E5E9E7;
}
</style>
""", unsafe_allow_html=True)

# Sample data for demonstration
if "products" not in st.session_state:
    st.session_state.products = [
        {"Crop": "Tomatoes", "Quantity (kg)": 1000, "Price (₹/kg)": 25, "Location": "Telangana", "Quality": "Grade A"},
        {"Crop": "Onions", "Quantity (kg)": 2000, "Price (₹/kg)": 30, "Location": "Maharashtra", "Quality": "Grade A"},
        {"Crop": "Chillies", "Quantity (kg)": 500, "Price (₹/kg)": 80, "Location": "Andhra Pradesh", "Quality": "Grade A"},
        {"Crop": "Mangoes", "Quantity (kg)": 800, "Price (₹/kg)": 60, "Location": "Telangana", "Quality": "Grade B"},
    ]

if "saved" not in st.session_state:
    st.session_state.saved = []

if "enquiries" not in st.session_state:
    st.session_state.enquiries = []

if "tenders" not in st.session_state:
    st.session_state.tenders = [
        {"Tender": "Road Construction Project", "Department": "Public Works", "Location": "Telangana", "Budget": "₹25 Lakhs", "Deadline": "30 December 2026"},
        {"Tender": "School Infrastructure", "Department": "Education", "Location": "Andhra Pradesh", "Budget": "₹15 Lakhs", "Deadline": "5 January 2027"},
        {"Tender": "Hospital Equipment Supply", "Department": "Health", "Location": "Hyderabad", "Budget": "₹10 Lakhs", "Deadline": "12 January 2027"},
        {"Tender": "Government IT Equipment", "Department": "IT", "Location": "Telangana", "Budget": "₹20 Lakhs", "Deadline": "20 January 2027"},
    ]

st.sidebar.title("🌱 TENDER BLOOM")
st.sidebar.caption("Demo platform | Sample data")
role = st.sidebar.selectbox(
    "Select your role",
    ["Home", "Business / Contractor", "Government Official", "Farmer / FPO", "International Buyer"],
)
st.sidebar.divider()
st.sidebar.info("Demonstration application. Records and AI outputs are simulated.")

st.markdown("<h1>🌱 TENDER BLOOM</h1>", unsafe_allow_html=True)
st.markdown("**Empowering Businesses. Connecting Farmers. Simplifying Opportunities.**")
st.caption("An integrated Tender Intelligence and AgriConnect platform.")
st.divider()

if role == "Home":
    st.title("Welcome to TENDER BLOOM")
    st.write(
        "One intelligent platform connecting government procurement opportunities "
        "with businesses and connecting farmers directly with domestic and international buyers."
    )
    c1, c2 = st.columns(2)
    with c1:
        st.subheader("🏢 Tender Intelligence")
        st.write("Discover government tenders, understand eligibility and prepare bid documents.")
        st.info("Choose Business / Contractor from the role selector to explore.")
    with c2:
        st.subheader("🌾 AgriConnect")
        st.write("Help farmers and FPOs sell their produce directly to domestic and international buyers.")
        st.info("Choose Farmer / FPO or International Buyer from the role selector.")
    st.divider()
    st.subheader("Our Four User Groups")
    cols = st.columns(4)
    for col, (icon, label) in zip(cols, [("🏢", "Businesses"), ("🏛️", "Government"), ("🌾", "Farmers"), ("🌍", "International Buyers")]):
        with col:
            st.markdown(f"### {icon}")
            st.write(label)
    st.success("Use the role selector in the left sidebar to explore each dashboard.")

elif role == "Business / Contractor":
    st.title("🏢 Business Dashboard")
    st.caption("Tender Intelligence | Sample procurement data")
    a, b, c, d = st.columns(4)
    a.metric("Available Tenders", len(st.session_state.tenders))
    b.metric("Saved Tenders", len(st.session_state.saved))
    c.metric("Applications", "3")
    d.metric("Document Readiness", "75%")
    st.divider()
    st.subheader("Find Government Tenders")
    keyword = st.text_input("Search tenders by keyword")
    filtered = [t for t in st.session_state.tenders if keyword.lower() in str(t).lower()]
    for i, tender in enumerate(filtered):
        with st.container(border=True):
            st.subheader(tender["Tender"])
            st.write(f"Department: {tender['Department']}")
            st.write(f"Location: {tender['Location']}")
            st.write(f"Budget: {tender['Budget']}")
            st.write(f"Deadline: {tender['Deadline']}")
            if st.button("Save Tender", key=f"save_{i}_{tender['Tender']}"):
                if tender["Tender"] not in st.session_state.saved:
                    st.session_state.saved.append(tender["Tender"])
                st.success("Tender saved!")
    st.divider()
    st.subheader("📄 Tender Document Analyzer (Demo)")
    uploaded = st.file_uploader("Upload a tender PDF", type=["pdf"])
    if uploaded:
        st.success("PDF uploaded successfully.")
        st.info("Demo mode: the PDF is received, but actual document extraction and AI analysis are not connected yet.")
    st.subheader("AI Tender Assistant (Simulated)")
    question = st.text_input("Ask a tender-related question")
    if st.button("Ask AI", key="business_ai") and question:
        st.write(
            "Demo AI response: Review the tender eligibility, financial requirements, "
            "required certificates and submission deadline. Verify all requirements against the original tender document."
        )
    st.subheader("Saved Tenders")
    st.write(st.session_state.saved)

elif role == "Government Official":
    st.title("🏛️ Government Dashboard")
    st.caption("Procurement Management | Fictional demonstration")
    a, b, c, d = st.columns(4)
    a.metric("Published Tenders", 12)
    b.metric("Received Bids", 28)
    c.metric("Under Review", 8)
    d.metric("Ongoing Projects", 6)
    st.divider()
    st.subheader("Create a Tender")
    with st.form("tender_form"):
        title = st.text_input("Tender title")
        department = st.selectbox("Department", ["Public Works", "Education", "Health", "IT"])
        location = st.text_input("Location")
        budget = st.text_input("Estimated budget")
        deadline = st.date_input("Submission deadline")
        submitted = st.form_submit_button("Publish Demo Tender")
        if submitted:
            if title and location and budget:
                st.session_state.tenders.append({
                    "Tender": title, "Department": department, "Location": location,
                    "Budget": budget, "Deadline": str(deadline),
                })
                st.success("Demo tender published!")
            else:
                st.warning("Please complete all fields.")
    st.divider()
    st.subheader("Bid Comparison")
    bids = pd.DataFrame([
        {"Bidder": "ABC Constructions", "Price": "₹20 Lakhs", "Documents": "Complete", "Experience": "5 years"},
        {"Bidder": "XYZ Builders", "Price": "₹22 Lakhs", "Documents": "Pending", "Experience": "3 years"},
        {"Bidder": "Green Infra", "Price": "₹21 Lakhs", "Documents": "Complete", "Experience": "7 years"},
    ])
    st.dataframe(bids, use_container_width=True)
    st.warning("AI-assisted comparisons are indicative only. Authorised officials must verify documents and make all final decisions.")
    st.subheader("Published Tenders")
    st.dataframe(pd.DataFrame(st.session_state.tenders), use_container_width=True)

elif role == "Farmer / FPO":
    st.title("🌾 Farmer Dashboard")
    st.caption("AgriConnect | Direct farm-to-buyer marketplace")
    products = st.session_state.products
    a, b, c, d = st.columns(4)
    a.metric("Listed Products", len(products))
    b.metric("Available Quantity", f"{sum(p['Quantity (kg)'] for p in products):,} kg")
    c.metric("Buyer Enquiries", len(st.session_state.enquiries))
    d.metric("Marketplace", "Active")
    st.divider()
    st.subheader("➕ List Your Agricultural Produce")
    with st.form("product_form"):
        crop = st.selectbox("Crop", ["Tomatoes", "Onions", "Potatoes", "Chillies", "Mangoes", "Other"])
        quantity = st.number_input("Quantity (kg)", min_value=1)
        price = st.number_input("Expected price (₹/kg)", min_value=1.0)
        location = st.text_input("Farm location")
        quality = st.selectbox("Quality grade", ["Grade A", "Grade B", "Grade C"])
        harvest = st.date_input("Harvest date", value=date.today())
        add = st.form_submit_button("Add Produce")
        if add:
            if location:
                st.session_state.products.append({
                    "Crop": crop, "Quantity (kg)": int(quantity), "Price (₹/kg)": float(price),
                    "Location": location, "Quality": quality,
                })
                st.success("Produce listed successfully!")
            else:
                st.warning("Enter your farm location.")
    st.divider()
    st.subheader("My Produce Listings")
    for i, product in enumerate(st.session_state.products):
        with st.container(border=True):
            st.write(f"### 🌱 {product['Crop']}")
            st.write(f"Quantity: {product['Quantity (kg)']} kg")
            st.write(f"Price: ₹{product['Price (₹/kg)']}/kg")
            st.write(f"Location: {product['Location']}")
            st.write(f"Quality: {product['Quality']}")
            if st.button("Delete Listing", key=f"delete_{i}"):
                st.session_state.products.pop(i)
                st.rerun()
    st.divider()
    st.subheader("💰 Estimated Revenue Calculator")
    q = st.number_input("Quantity to sell (kg)", min_value=0, key="calc_q")
    p = st.number_input("Selling price per kg (₹)", min_value=0.0, key="calc_p")
    cost = st.number_input("Estimated expenses (₹)", min_value=0.0)
    if st.button("Calculate Earnings"):
        revenue = q * p
        st.metric("Gross Revenue", f"₹{revenue:,.2f}")
        st.metric("Estimated Net Earnings", f"₹{revenue-cost:,.2f}")
        st.caption("Illustrative calculation; not a guaranteed profit.")
    st.divider()
    st.subheader("Buyer Enquiries")
    st.write(st.session_state.enquiries)

elif role == "International Buyer":
    st.title("🌍 International Buyer Dashboard")
    st.caption("AgriConnect | Global agricultural sourcing")
    a, b, c, d = st.columns(4)
    a.metric("Available Products", len(st.session_state.products))
    b.metric("Enquiries Sent", len(st.session_state.enquiries))
    c.metric("Orders in Progress", 2)
    d.metric("Suppliers", 4)
    st.divider()
    st.subheader("Discover Agricultural Produce")
    search = st.text_input("Search crop or location")
    filtered = [p for p in st.session_state.products if search.lower() in str(p).lower()]
    for i, product in enumerate(filtered):
        with st.container(border=True):
            st.subheader("🌾 " + product["Crop"])
            st.write("Available quantity:", product["Quantity (kg)"], "kg")
            st.write("Expected price:", f"₹{product['Price (₹/kg)']}/kg")
            st.write("Location:", product["Location"])
            st.write("Quality:", product["Quality"])
            if st.button("Send Enquiry", key=f"enquiry_{i}"):
                st.session_state.enquiries.append({
                    "Buyer": "Demo International Buyer", "Product": product["Crop"],
                    "Quantity": product["Quantity (kg)"], "Status": "New enquiry",
                })
                st.success("Enquiry submitted!")
    st.divider()
    st.subheader("Import Planning Checklist")
    for item in [
        "Verify supplier and product details",
        "Check applicable export documentation",
        "Confirm destination-country requirements",
        "Plan packaging and cold-chain logistics",
        "Obtain shipping and customs quotations",
    ]:
        st.checkbox(item)
    st.info("Import guidance is indicative. Verify requirements with relevant authorities.")

st.divider()
st.markdown(
    "<center>🌱 <b>TENDER BLOOM</b> | Empowering Businesses. Connecting Farmers.</center>",
    unsafe_allow_html=True,
)
st.caption("Prototype demonstration • Fictional sample data • Simulated AI")
