import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title="Stroke Data Analytics", page_icon="🩺", layout="wide")


st.markdown("""
<style>

/* =================================
   1. GLOBAL THEME
================================= */

.stApp,
[data-testid="stAppViewContainer"] {
    background-color: #0B1120 !important;
    color: #F8FAFC !important;
}

header[data-testid="stHeader"] {
    background-color: #0B1120 !important;
}

.block-container {
    padding: 2rem 2.5rem !important;
    max-width: 1500px;
}

/* All main text */
.stMarkdown,
.stMarkdown p,
.stMarkdown li,
.stMarkdown span {
    color: #E2E8F0;
}

h1, h2, h3, h4 {
    color: #F8FAFC !important;
    font-weight: 700 !important;
}

/* =================================
   2. SIDEBAR
================================= */

[data-testid="stSidebar"] {
    background-color: #111C2E !important;
    border-right: 1px solid #334B68 !important;
}

[data-testid="stSidebar"] * {
    color: #E2E8F0;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] label {
    color: #FFFFFF !important;
}

/* =================================
   3. METRIC CARDS
================================= */

[data-testid="stMetric"] {
    background: linear-gradient(
        145deg,
        #17263D,
        #1C304B
    ) !important;

    border: 1px solid #334B68 !important;
    border-radius: 16px !important;
    padding: 22px !important;
    box-shadow: 0 5px 20px rgba(0,0,0,0.20);
}

[data-testid="stMetricLabel"],
[data-testid="stMetricLabel"] p {
    color: #CBD5E1 !important;
}

[data-testid="stMetricValue"] {
    color: #22D3EE !important;
    font-size: 2rem !important;
    font-weight: 700 !important;
}

/* =================================
   4. INFO / ALERT BOX
================================= */

[data-testid="stAlert"] {
    background-color: #172C46 !important;
    border: 1px solid #315477 !important;
    border-radius: 14px !important;
}

[data-testid="stAlert"] p,
[data-testid="stAlert"] span,
[data-testid="stAlert"] div {
    color: #F1F5F9 !important;
}

/* =================================
   5. FILE UPLOADER
================================= */

[data-testid="stFileUploader"] {
    background: #17263D !important;
    border: 1px dashed #22D3EE !important;
    border-radius: 14px !important;
    padding: 12px !important;
}

[data-testid="stFileUploaderDropzone"] {
    background: #1E3048 !important;
    border: 1px dashed #52718F !important;
}

[data-testid="stFileUploaderDropzone"] * {
    color: #FFFFFF !important;
}

[data-testid="stFileUploader"] button {
    background: #0891B2 !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 8px !important;
}

/* =================================
   6. SELECTBOX - IMPORTANT FIX
================================= */

/* Main selectbox container */
[data-testid="stSelectbox"] [data-baseweb="select"] > div {
    background: #1D4ED8 !important;
    background-color: #1D4ED8 !important;
    border: 1px solid #60A5FA !important;
    border-radius: 10px !important;
    min-height: 45px !important;
    box-shadow: none !important;
}

/* Inner selectbox elements */
[data-testid="stSelectbox"] [data-baseweb="select"] > div > div {
    background: transparent !important;
}

/* Selected value - force readable white text */
[data-testid="stSelectbox"] [data-baseweb="select"] span,
[data-testid="stSelectbox"] [data-baseweb="select"] div,
[data-testid="stSelectbox"] [data-baseweb="select"] input {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    opacity: 1 !important;
}

/* Arrow */
[data-testid="stSelectbox"] [data-baseweb="select"] svg {
    color: #FFFFFF !important;
    fill: #FFFFFF !important;
}

/* =================================
   7. SELECTBOX DROPDOWN MENU
================================= */

[data-baseweb="popover"] {
    background: #111C2E !important;
    border: 1px solid #334B68 !important;
    border-radius: 10px !important;
}

[data-baseweb="popover"] [role="listbox"] {
    background: #111C2E !important;
}

[data-baseweb="popover"] [role="option"] {
    background: #111C2E !important;
    color: #FFFFFF !important;
}

[data-baseweb="popover"] [role="option"] * {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

/* Hover option */
[data-baseweb="popover"] [role="option"]:hover {
    background: #1D4ED8 !important;
}

/* =================================
   8. NAVIGATION TABS
================================= */

[data-testid="stTabs"] [role="tablist"] {
    background: #17263D !important;
    border-radius: 12px !important;
    padding: 7px !important;
    gap: 8px !important;
}

[data-testid="stTabs"] button {
    color: #FFF87F !important;
    background: transparent !important;
    font-weight: 600 !important;
    border-radius: 8px !important;
    padding: 10px 16px !important;
}

[data-testid="stTabs"] button p {
    color: #FFFFFF !important;
}

[data-testid="stTabs"] button[aria-selected="true"] {
    background: #FFF87F !important;
    color: #172033 !important;
}

[data-testid="stTabs"] button[aria-selected="true"] p {
    color: #172033 !important;
}

[data-testid="stTabs"] button:hover {
    background: #243A55 !important;
    color: #FFFFFF !important;
}

[data-testid="stTabs"] [data-baseweb="tab-highlight"] {
    background: #22D3EE !important;
}

/* =================================
   9. DATA TABLES
================================= */

[data-testid="stTable"] {
    background: #17263D !important;
    border: 1px solid #334B68 !important;
    border-radius: 12px !important;
    overflow: hidden !important;
}

[data-testid="stTable"] table {
    background: #17263D !important;
    color: #E2E8F0 !important;
    border-collapse: collapse !important;
}

[data-testid="stTable"] th {
    background: #243A55 !important;
    color: #22D3EE !important;
    font-weight: 700 !important;
    padding: 13px !important;
    border-bottom: 1px solid #405875 !important;
}

[data-testid="stTable"] td {
    background: #17263D !important;
    color: #FFFFFF !important;
    padding: 11px !important;
    border-bottom: 1px solid #334B68 !important;
}

[data-testid="stDataFrame"] {
    border: 1px solid #334B68 !important;
    border-radius: 12px !important;
    overflow: hidden !important;
}

/* =================================
   10. BUTTONS
================================= */

.stButton > button,
.stDownloadButton > button {
    background: #0891B2 !important;
    color: #FFFFFF !important;
    border: 1px solid #22D3EE !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
    padding: 8px 18px !important;
    transition: 0.2s ease;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    background: #22D3EE !important;
    color: #0B1120 !important;
    border-color: #22D3EE !important;
}

/* =================================
   11. DIVIDERS & SCROLLBAR
================================= */

hr {
    border-color: #334B68 !important;
}

::-webkit-scrollbar {
    width: 8px;
    height: 8px;
}

::-webkit-scrollbar-track {
    background: #0B1120;
}

::-webkit-scrollbar-thumb {
    background: #334B68;
    border-radius: 10px;
}

::-webkit-scrollbar-thumb:hover {
    background: #22D3EE;
}

/* =================================
   FIX 1: SIDEBAR STROKE SELECTBOX
================================= */

/* Selectbox background */
[data-testid="stSidebar"] [data-testid="stSelectbox"]
[data-baseweb="select"] > div {
    background: #1E3A5F !important;
    background-color: #1E3A5F !important;
    border: 2px solid #3B82F6 !important;
    border-radius: 10px !important;
}

/* Selected value text */
[data-testid="stSidebar"] [data-testid="stSelectbox"]
[data-baseweb="select"] span {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    opacity: 1 !important;
}

/* Input and placeholder */
[data-testid="stSidebar"] [data-testid="stSelectbox"] input {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    caret-color: #22D3EE !important;
}

/* Arrow */
[data-testid="stSidebar"] [data-testid="stSelectbox"] svg {
    color: #22D3EE !important;
    fill: #22D3EE !important;
}

/* =================================
   FIX 2: DROPDOWN OPTIONS
================================= */

[data-baseweb="popover"],
[data-baseweb="menu"],
[data-baseweb="popover"] ul {
    background-color: #17263D !important;
}

[data-baseweb="popover"] [role="option"] {
    background-color: #17263D !important;
    color: #FFFFFF !important;
}

[data-baseweb="popover"] [role="option"] span,
[data-baseweb="popover"] [role="option"] div {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

[data-baseweb="popover"] [role="option"]:hover {
    background-color: #2563EB !important;
}

/* =====================================
   FINAL TEXT CONTRAST FIX
===================================== */

/* 1. LIGHT SELECT BOXES - DARK TEXT */
[data-testid="stSelectbox"] [data-baseweb="select"] > div {
    background-color: #F8FAFC !important;
    border: 1px solid #94A3B8 !important;
}

[data-testid="stSelectbox"] [data-baseweb="select"] div,
[data-testid="stSelectbox"] [data-baseweb="select"] span,
[data-testid="stSelectbox"] [data-baseweb="select"] input {
    color: #172033 !important;
    -webkit-text-fill-color: #172033 !important;
    opacity: 1 !important;
}

[data-testid="stSelectbox"] [data-baseweb="select"] svg {
    color: #2563EB !important;
    fill: #2563EB !important;
}

/* 2. DROPDOWN MENU - DARK TEXT */
[data-baseweb="popover"],
[data-baseweb="menu"],
[data-baseweb="popover"] ul {
    background-color: #F8FAFC !important;
}

[data-baseweb="popover"] [role="option"],
[data-baseweb="popover"] [role="option"] * {
    background-color: transparent !important;
    color: #172033 !important;
    -webkit-text-fill-color: #172033 !important;
}

[data-baseweb="popover"] [role="option"]:hover {
    background-color: #DBEAFE !important;
}

/* 3. INFO BOX - DARK TEXT */
[data-testid="stAlert"] {
    background-color: #DBEAFE !important;
    border: 1px solid #60A5FA !important;
}

[data-testid="stAlert"] p,
[data-testid="stAlert"] span,
[data-testid="stAlert"] div {
    color: #172033 !important;
    -webkit-text-fill-color: #172033 !important;
}

/* 4. WIDGET LABELS - WHITE ON DARK BACKGROUND */
[data-testid="stWidgetLabel"],
[data-testid="stWidgetLabel"] p,
[data-testid="stWidgetLabel"] label {
    color: #F1F5F9 !important;
    -webkit-text-fill-color: #F1F5F9 !important;
}

/* 5. SIDEBAR LABELS */
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] label p {
    color: #F1F5F9 !important;
    -webkit-text-fill-color: #F1F5F9 !important;
}

/* 6. NORMAL INPUTS - DARK TEXT */
[data-testid="stTextInput"] input,
[data-testid="stNumberInput"] input {
    background-color: #F8FAFC !important;
    color: #172033 !important;
    -webkit-text-fill-color: #172033 !important;
}

/* =====================================
   FORCE SIDEBAR SELECTBOX TEXT
===================================== */

[data-testid="stSidebar"] [data-testid="stSelectbox"] [data-baseweb="select"] {
    background: #F8FAFC !important;
}

[data-testid="stSidebar"] [data-testid="stSelectbox"] [data-baseweb="select"] > div {
    background: #F8FAFC !important;
    border: 2px solid #3B82F6 !important;
}

/* Selected value */
[data-testid="stSidebar"] [data-testid="stSelectbox"] 
[class*="singleValue"],
[data-testid="stSidebar"] [data-testid="stSelectbox"] 
[class*="placeholder"] {
    color: #172033 !important;
    -webkit-text-fill-color: #172033 !important;
    opacity: 1 !important;
}

/* All text inside selectbox */
[data-testid="stSidebar"] [data-testid="stSelectbox"] [role="combobox"],
[data-testid="stSidebar"] [data-testid="stSelectbox"] [role="combobox"] * {
    color: #172033 !important;
    -webkit-text-fill-color: #172033 !important;
    opacity: 1 !important;
}

/* Dropdown arrow */
[data-testid="stSidebar"] [data-testid="stSelectbox"] svg {
    color: #2563EB !important;
    fill: #2563EB !important;
}

/* =====================================
   FORCE NAVIGATION TEXT VISIBILITY
===================================== */

[data-testid="stTabs"] button,
[data-testid="stTabs"] button *,
[data-testid="stTabs"] [role="tab"],
[data-testid="stTabs"] [role="tab"] * {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    opacity: 1 !important;
}

/* Active tab */
[data-testid="stTabs"] [role="tab"][aria-selected="true"] {
    background: #2563EB !important;
    border-radius: 8px !important;
}

[data-testid="stTabs"] [role="tab"][aria-selected="true"] * {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

/* Hover */
[data-testid="stTabs"] [role="tab"]:hover {
    background: #1E3A5F !important;
}

/* ===== FINAL FIX FOR STREAMLIT CLOUD ===== */

/* 1. Stroke Status - Light background + Dark text */
[data-testid="stSelectbox"] [data-baseweb="select"] > div {
    background-color: #F8FAFC !important;
    border: 2px solid #3B82F6 !important;
}

[data-testid="stSelectbox"] [data-baseweb="select"] * {
    color: #172033 !important;
    -webkit-text-fill-color: #172033 !important;
    opacity: 1 !important;
}

/* Dropdown arrow */
[data-testid="stSelectbox"] svg {
    color: #2563EB !important;
    fill: #2563EB !important;
}

/* 2. Info Box - Light blue + Dark text */
[data-testid="stAlert"] {
    background: #DBEAFE !important;
    background-color: #DBEAFE !important;
    border: 1px solid #60A5FA !important;
    border-radius: 14px !important;
}

[data-testid="stAlert"] p,
[data-testid="stAlert"] span,
[data-testid="stAlert"] div,
[data-testid="stAlert"] [data-testid="stMarkdownContainer"] {
    color: #172033 !important;
    -webkit-text-fill-color: #172033 !important;
    opacity: 1 !important;
}

/* 3. Keep widget labels readable */
[data-testid="stWidgetLabel"],
[data-testid="stWidgetLabel"] p,
[data-testid="stSidebar"] label {
    color: #F1F5F9 !important;
    -webkit-text-fill-color: #F1F5F9 !important;
}


</style>
""", unsafe_allow_html=True)


# =================================
# 11. PLOTLY CHART THEME
# =================================

def style_chart(fig):

    fig.update_layout(
        template="plotly_dark",

        paper_bgcolor="#0B1120",
        plot_bgcolor="#111C2E",

        font=dict(
            family="Arial",
            color="#F1F5F9",
            size=13
        ),

        title_font=dict(
            color="#F8FAFC",
            size=19
        ),

        legend=dict(
            font=dict(color="#CBD5E1"),
            bgcolor="rgba(17,28,46,0.7)"
        ),

        margin=dict(
            t=55,
            b=40,
            l=40,
            r=30
        ),

        hoverlabel=dict(
            bgcolor="#17263D",
            font_color="#F8FAFC",
            bordercolor="#22D3EE"
        )
    )

    fig.update_xaxes(
        gridcolor="#26364D",
        zerolinecolor="#334B68",
        tickfont=dict(color="#CBD5E1"),
        title_font=dict(color="#E2E8F0")
    )

    fig.update_yaxes(
        gridcolor="#26364D",
        zerolinecolor="#334B68",
        tickfont=dict(color="#CBD5E1"),
        title_font=dict(color="#E2E8F0")
    )

    return fig

@st.cache_data
def load_and_preprocess(file):
    raw = pd.read_csv(file)
    data = raw.copy()
    # Match the preprocessing steps in the supplied notebook.
    data = data[data["gender"] != "Other"].copy()
    data["bmi"] = data["bmi"].fillna(data["bmi"].median())
    data = data.drop_duplicates()
    data = data.drop(columns=["id"], errors="ignore")
    data = data.reset_index(drop=True)
    cleaned_readable = data.copy()
    cat_cols = [c for c in ["gender", "work_type", "smoking_status", "ever_married", "Residence_type"] if c in data.columns]
    encoded = pd.get_dummies(data, columns=cat_cols, drop_first=True, dtype=int)
    return raw, cleaned_readable, encoded

st.sidebar.title("🩺 Stroke Analytics")
st.sidebar.caption("Healthcare dataset exploration")
upload = st.sidebar.file_uploader("Upload CSV dataset", type=["csv"])
source = upload if upload is not None else "healthcare-dataset-stroke-data.csv"

try:
    raw_df, clean_df, encoded_df = load_and_preprocess(source)
except Exception as e:
    st.error(f"Could not load the dataset: {e}")
    st.stop()

st.title("Healthcare Data Analytics Dashboard")
st.caption("Exploring the Stroke Prediction dataset after the preprocessing steps documented in the notebook.")

# Sidebar filters affect visual exploration only; the underlying data is not modified.
st.sidebar.subheader("Explore the data")
stroke_filter = st.sidebar.selectbox("Stroke status", ["All records", "Stroke", "No stroke"])
view_df = clean_df.copy()
if stroke_filter == "Stroke":
    view_df = view_df[view_df["stroke"] == 1]
elif stroke_filter == "No stroke":
    view_df = view_df[view_df["stroke"] == 0]

n_records = len(clean_df)
stroke_count = int(clean_df["stroke"].sum())
nonstroke_count = n_records - stroke_count
stroke_rate = (stroke_count / n_records * 100) if n_records else 0

k1, k2, k3, k4 = st.columns(4)
k1.metric("Cleaned records", f"{n_records:,}")
k2.metric("Features after encoding", f"{encoded_df.shape[1]-1}")
k3.metric("Stroke cases", f"{stroke_count:,}")
k4.metric("Stroke rate", f"{stroke_rate:.1f}%")

st.info("This dashboard applies the notebook's cleaning and encoding steps to the supplied CSV. Scaling, train/test splitting, and SMOTE are model-preparation steps and are not applied to the full dataset shown here.")

tab1, tab2, tab3, tab4, tab5 = st.tabs(["Overview", "Visualizations", "Risk Factors", "Data Explorer", "Preprocessing"])

with tab1:
    st.subheader("Dataset overview")
    left, right = st.columns([1, 1])
    with left:
        counts = pd.DataFrame({"Stroke status": ["No stroke", "Stroke"], "Records": [nonstroke_count, stroke_count]})
        fig = px.pie(counts, names="Stroke status", values="Records", hole=0.58,
                     color="Stroke status", color_discrete_map={"No stroke": "#8ba6c9", "Stroke": "#e17b70"})
        fig.update_layout(margin=dict(t=20,b=10,l=10,r=10), legend_title="")
        st.plotly_chart(style_chart(fig), use_container_width=True)
    with right:
        st.markdown("**Dataset snapshot**")
        summary = pd.DataFrame({"Metric": ["Original rows", "Original columns", "Rows after removing 'Other'", "Missing BMI values filled", "Duplicate rows removed", "Encoded columns"],
                                "Value": [len(raw_df), raw_df.shape[1], len(clean_df), int(raw_df["bmi"].isna().sum()), int(clean_df.duplicated().sum()), encoded_df.shape[1]]})
        st.dataframe(summary, hide_index=True, use_container_width=True)
    st.subheader("Preview of cleaned data")
    st.dataframe(view_df.head(12), use_container_width=True, hide_index=True)

with tab2:
    st.subheader("Feature distributions")
    numeric_cols = [c for c in ["age", "avg_glucose_level", "bmi"] if c in view_df.columns]
    if numeric_cols:
        chosen = st.selectbox("Choose a numeric feature", numeric_cols)
        fig = px.histogram(view_df, x=chosen, color="stroke", nbins=30, marginal="box",
                           color_discrete_map={0: "#8ba6c9", 1: "#e17b70"},
                           labels={"stroke": "Stroke (0 = No, 1 = Yes)"}, title=f"Distribution of {chosen}")
        st.plotly_chart(style_chart(fig), use_container_width=True)
    cat_cols = [c for c in ["gender", "work_type", "smoking_status", "ever_married", "Residence_type"] if c in view_df.columns]
    chosen_cat = st.selectbox("Choose a categorical feature", cat_cols)
    cat_counts = view_df.groupby([chosen_cat, "stroke"]).size().reset_index(name="Records")
    fig = px.bar(cat_counts, x=chosen_cat, y="Records", color="stroke", barmode="group",
                 color_discrete_map={0: "#8ba6c9", 1: "#e17b70"},
                 labels={"stroke": "Stroke (0 = No, 1 = Yes)"}, title=f"{chosen_cat} by stroke status")
    st.plotly_chart(style_chart(fig), use_container_width=True)

with tab3:
    st.subheader("Explore selected health indicators")
    c1, c2 = st.columns(2)
    with c1:
        risk_col = st.selectbox("Compare a health indicator", ["hypertension", "heart_disease"])
        risk = view_df.groupby([risk_col, "stroke"]).size().reset_index(name="Records")
        risk[risk_col] = risk[risk_col].map({0: "No", 1: "Yes"})
        fig = px.bar(risk, x=risk_col, y="Records", color="stroke", barmode="group",
                     color_discrete_map={0: "#8ba6c9", 1: "#e17b70"},
                     labels={risk_col: risk_col.replace("_", " ").title(), "stroke": "Stroke (0 = No, 1 = Yes)"})
        st.plotly_chart(style_chart(fig), use_container_width=True)
    with c2:
        age_group = pd.cut(view_df["age"], bins=[0, 18, 35, 50, 65, 120], labels=["0–18", "19–35", "36–50", "51–65", "66+"])
        age_data = view_df.assign(age_group=age_group).groupby(["age_group", "stroke"], observed=False).size().reset_index(name="Records")
        fig = px.bar(age_data, x="age_group", y="Records", color="stroke", barmode="group",
                     color_discrete_map={0: "#8ba6c9", 1: "#e17b70"},
                     labels={"age_group": "Age group", "stroke": "Stroke (0 = No, 1 = Yes)"}, title="Age groups by stroke status")
        st.plotly_chart(style_chart(fig), use_container_width=True)
    st.subheader("Correlation between numeric features")
    corr_cols = [c for c in ["age", "hypertension", "heart_disease", "avg_glucose_level", "bmi", "stroke"] if c in clean_df.columns]
    corr = clean_df[corr_cols].corr(numeric_only=True)
    fig = px.imshow(corr, text_auto=".2f", aspect="auto", color_continuous_scale="RdBu_r", zmin=-1, zmax=1)
    st.plotly_chart(style_chart(fig), use_container_width=True)
    st.caption("Correlations describe associations in this dataset; they do not establish causation or provide a medical diagnosis.")

with tab4:
    st.subheader("Processed dataset")
    st.write("The table below shows the cleaned dataset after missing-value handling, duplicate removal, dropping the ID column, and one-hot encoding.")
    st.caption(f"Showing {len(encoded_df):,} rows and {encoded_df.shape[1]} columns.")
    st.dataframe(encoded_df, use_container_width=True, height=420)
    csv_bytes = encoded_df.to_csv(index=False).encode("utf-8")
    st.download_button("Download processed dataset (CSV)", data=csv_bytes,
                       file_name="stroke_processed_dataset.csv", mime="text/csv")

with tab5:
    st.subheader("Preprocessing workflow")
    steps = [
        ("1", "Load original CSV", f"{len(raw_df):,} rows × {raw_df.shape[1]} columns"),
        ("2", "Remove the single 'Other' gender record", f"{int((raw_df['gender'] == 'Other').sum())} record(s) removed"),
        ("3", "Handle missing BMI values", f"{int(raw_df['bmi'].isna().sum())} missing value(s) filled using the median"),
        ("4", "Remove duplicates and ID", "Duplicate rows checked; ID column dropped"),
        ("5", "Keep glucose outliers", "IQR outliers retained, matching the notebook decision"),
        ("6", "One-hot encode categorical features", f"Final encoded shape: {encoded_df.shape[0]:,} × {encoded_df.shape[1]}"),
    ]
    for num, title, detail in steps:
        with st.container(border=True):
            st.markdown(f"**{num}. {title}**")
            st.caption(detail)
    st.warning("The notebook also performs an 80/20 stratified train/test split, scales selected features using training data only, and applies SMOTE to the training set only. Those operations are intentionally kept out of the full-dataset dashboard to avoid presenting synthetic SMOTE rows as real patients.")

st.divider()
st.caption("Created by Asmaa Aly & Not intended for clinical use")
