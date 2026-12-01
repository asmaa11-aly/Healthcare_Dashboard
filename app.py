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
