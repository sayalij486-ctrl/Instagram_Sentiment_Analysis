
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

# -----------------------------------
# PAGE SETTINGS
# -----------------------------------
st.set_page_config(
    page_title="Instagram Review Intelligence",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
)

GOLD = "#D4AF37"
LIGHT_GOLD = "#F5DE9B"
DARK = "#08090D"
COLORS = {
    "Positive": "#D4AF37",
    "Negative": "#E36B6B",
    "Neutral": "#9A9AA5"
}

# -----------------------------------
# PREMIUM CSS
# -----------------------------------
st.markdown("""
<style>
.stApp {
    background: #08090D;
    color: #F5F5F5;
}
[data-testid="stSidebar"] {
    background: #11141C;
    border-right: 1px solid #806B32;
}
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}
h1, h2, h3 {
    color: #F5DE9B !important;
}
div[data-testid="stMetric"] {
    background: linear-gradient(145deg,#1B1D25,#101218);
    border: 1px solid #A88B3B;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0 5px 20px #00000055;
}
div[data-testid="stMetricLabel"] {
    color: #C5B98F !important;
}
div[data-testid="stMetricValue"] {
    color: #F5DE9B !important;
}
.stButton button, .stDownloadButton button {
    background: linear-gradient(100deg,#B28B28,#F3D77C);
    color: #101010;
    border: none;
    border-radius: 9px;
    font-weight: 700;
}
hr {
    border-color: #5C4B25;
}
</style>
""", unsafe_allow_html=True)


# -----------------------------------
# LOAD DATA
# -----------------------------------
@st.cache_data
def load_data(file):
    return pd.read_csv(file)

st.sidebar.markdown("# ✦ CONTROL CENTER")
st.sidebar.caption("Instagram Analytics | Premium Edition")

uploaded_file = st.sidebar.file_uploader(
    "Upload Instagram CSV",
    type=["csv"]
)

default_file = Path("instagram_reviews_cleaned.csv")

if uploaded_file is not None:
    df = load_data(uploaded_file)
elif default_file.exists():
    df = load_data(str(default_file))
else:
    st.warning("Please upload instagram_reviews_cleaned.csv")
    st.stop()

df.columns = df.columns.str.strip()

required = ["sentiment", "at", "score"]

missing = [col for col in required if col not in df.columns]

if missing:
    st.error(f"Missing columns: {missing}")
    st.stop()

df["at"] = pd.to_datetime(df["at"], errors="coerce")
df["score"] = pd.to_numeric(df["score"], errors="coerce")
df["sentiment"] = df["sentiment"].astype(str).str.title()

df = df.dropna(subset=["at", "score", "sentiment"]).copy()

if df.empty:
    st.error("No valid data available.")
    st.stop()

review_col = "content" if "content" in df.columns else "cleaned_content"

if review_col not in df.columns:
    df["review_text"] = "Review text unavailable"
    review_col = "review_text"

df["Review Date"] = df["at"].dt.date


# -----------------------------------
# SIDEBAR FILTERS
# -----------------------------------
st.sidebar.markdown("---")
st.sidebar.markdown("### ◉ SENTIMENT")

sentiment_options = sorted(df["sentiment"].unique().tolist())

selected_sentiments = st.sidebar.multiselect(
    "Choose sentiment",
    sentiment_options,
    default=sentiment_options
)

st.sidebar.markdown("### ★ RATING")

rating_options = sorted(df["score"].unique().tolist())

selected_ratings = st.sidebar.multiselect(
    "Choose star rating",
    rating_options,
    default=rating_options
)

st.sidebar.markdown("### ◷ DATE RANGE")

min_date = df["Review Date"].min()
max_date = df["Review Date"].max()

date_range = st.sidebar.date_input(
    "Select dates",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

st.sidebar.markdown("### 🔎 SEARCH")

search_text = st.sidebar.text_input(
    "Search review keywords",
    placeholder="Enter a word..."
)

# -----------------------------------
# FILTER DATA
# -----------------------------------
if len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date = end_date = date_range[0]

filtered = df[
    (df["sentiment"].isin(selected_sentiments))
    & (df["score"].isin(selected_ratings))
    & (df["Review Date"] >= start_date)
    & (df["Review Date"] <= end_date)
].copy()

if search_text:
    filtered = filtered[
        filtered[review_col].fillna("").astype(str)
        .str.contains(search_text, case=False, na=False)
    ]

# -----------------------------------
# HEADER
# -----------------------------------
st.markdown("""
<div style="padding:15px 0 25px 0;
border-bottom:1px solid #806B32;">
<p style="color:#D4AF37;letter-spacing:5px;
font-size:12px;font-weight:bold;">
CUSTOMER EXPERIENCE • DATA INTELLIGENCE
</p>
<h1 style="font-size:36px;margin:5px 0;">
✦ INSTAGRAM REVIEW INTELLIGENCE
</h1>
<p style="color:#A5A5AD;">
Premium Interactive Sentiment Analytics Dashboard
</p>
</div>
""", unsafe_allow_html=True)

st.write("")

# -----------------------------------
# KPI CARDS
# -----------------------------------
total = len(filtered)
average = filtered["score"].mean() if total else 0

positive = (filtered["sentiment"] == "Positive").sum()
negative = (filtered["sentiment"] == "Negative").sum()
neutral = (filtered["sentiment"] == "Neutral").sum()

st.markdown("## ✦ EXECUTIVE OVERVIEW")

k1, k2, k3, k4, k5 = st.columns(5)

k1.metric("TOTAL REVIEWS", f"{total:,}")
k2.metric("AVERAGE RATING", f"{average:.2f} ★")
k3.metric("POSITIVE", f"{positive:,}")
k4.metric("NEGATIVE", f"{negative:,}")
k5.metric("NEUTRAL", f"{neutral:,}")

st.markdown("---")

# -----------------------------------
# CHART HELPER
# -----------------------------------
def premium_chart(fig, height=380):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#E5E5E5"),
        title_font=dict(color=LIGHT_GOLD, size=19),
        height=height,
        margin=dict(l=20, r=20, t=60, b=20),
        hoverlabel=dict(
            bgcolor="#1B1D25",
            font_color="#F5DE9B"
        )
    )
    return fig


# -----------------------------------
# TABS
# -----------------------------------
overview, sentiment_tab, rating_tab, date_tab, reviews_tab, business_tab = st.tabs([
    "✦ Overview",
    "◉ Sentiment",
    "★ Rating Analysis",
    "◷ Date Analysis",
    "▤ Customer Reviews",
    "♛ Business Insights"
])

# -----------------------------------
# OVERVIEW
# -----------------------------------
with overview:
    st.markdown("### Customer Experience Overview")

    left, right = st.columns(2)

    sentiment_counts = (
        filtered["sentiment"]
        .value_counts()
        .reindex(["Positive", "Negative", "Neutral"])
        .fillna(0)
        .reset_index()
    )
    sentiment_counts.columns = ["Sentiment", "Count"]

    with left:
        fig = px.pie(
            sentiment_counts,
            names="Sentiment",
            values="Count",
            hole=0.68,
            color="Sentiment",
            color_discrete_map=COLORS
        )
        fig.update_traces(
            textinfo="percent+label",
            marker=dict(line=dict(color=DARK, width=3))
        )
        fig.update_layout(title="Sentiment Distribution")
        st.plotly_chart(
            premium_chart(fig),
            use_container_width=True,
            key="overview_sentiment"
        )

    with right:
        rating_counts = (
            filtered["score"]
            .value_counts()
            .sort_index()
            .reset_index()
        )
        rating_counts.columns = ["Rating", "Reviews"]

        fig = px.bar(
            rating_counts,
            x="Rating",
            y="Reviews",
            text="Reviews",
            color="Reviews",
            color_continuous_scale=["#70551A", GOLD, LIGHT_GOLD]
        )
        fig.update_traces(textposition="outside")
        fig.update_layout(
            title="Star Rating Distribution",
            coloraxis_showscale=False
        )
        st.plotly_chart(
            premium_chart(fig),
            use_container_width=True,
            key="overview_rating"
        )

    st.markdown("### Business Snapshot")

    a, b = st.columns(2)

    a.metric(
        "Positive Review Share",
        f"{positive / total * 100:.1f}%" if total else "0%"
    )

    b.metric(
        "Negative Review Share",
        f"{negative / total * 100:.1f}%" if total else "0%"
    )


# -----------------------------------
# SENTIMENT ANALYSIS
# -----------------------------------
with sentiment_tab:
    st.markdown("## ◉ SENTIMENT INTELLIGENCE")

    sentiment_counts = (
        filtered["sentiment"]
        .value_counts()
        .reset_index()
    )
    sentiment_counts.columns = ["Sentiment", "Count"]

    fig = px.bar(
        sentiment_counts,
        x="Sentiment",
        y="Count",
        text="Count",
        color="Sentiment",
        color_discrete_map=COLORS
    )

    fig.update_traces(textposition="outside")
    fig.update_layout(title="Customer Sentiment Comparison")

    st.plotly_chart(
        premium_chart(fig, 420),
        use_container_width=True,
        key="sentiment_bar"
    )

    st.markdown("### Sentiment Breakdown")

    for name, count in [
        ("Positive", positive),
        ("Negative", negative),
        ("Neutral", neutral)
    ]:
        percentage = count / total if total else 0
        st.write(f"**{name}: {count} reviews ({percentage:.1%})**")
        st.progress(percentage)


# -----------------------------------
# RATING ANALYSIS
# -----------------------------------
with rating_tab:
    st.markdown("## ★ RATING INTELLIGENCE")

    left, right = st.columns(2)

    rating_counts = (
        filtered["score"]
        .value_counts()
        .sort_index()
        .reset_index()
    )
    rating_counts.columns = ["Rating", "Reviews"]

    with left:
        fig = px.bar(
            rating_counts,
            x="Rating",
            y="Reviews",
            text="Reviews",
            color="Reviews",
            color_continuous_scale=["#70551A", GOLD, LIGHT_GOLD]
        )
        fig.update_layout(
            title="Rating Distribution",
            coloraxis_showscale=False
        )
        fig.update_traces(textposition="outside")

        st.plotly_chart(
            premium_chart(fig),
            use_container_width=True,
            key="rating_bar"
        )

    with right:
        cross = pd.crosstab(
            filtered["score"],
            filtered["sentiment"]
        ).reset_index()

        fig = px.bar(
            cross,
            x="score",
            y=["Positive", "Negative", "Neutral"],
            barmode="stack",
            color_discrete_map=COLORS
        )
        fig.update_layout(
            title="Rating vs Sentiment",
            xaxis_title="Star Rating",
            yaxis_title="Reviews"
        )

        st.plotly_chart(
            premium_chart(fig),
            use_container_width=True,
            key="rating_sentiment"
        )

    st.markdown("### Rating Statistics")

    if total:
        st.write(f"Average Rating: **{average:.2f} / 5**")
        st.write(f"Highest Rating: **{filtered['score'].max():.0f}**")
        st.write(f"Lowest Rating: **{filtered['score'].min():.0f}**")


# -----------------------------------
# DATE ANALYSIS
# -----------------------------------
with date_tab:
    st.markdown("## ◷ DATE-WISE REVIEW ANALYSIS")

    if total:
        daily = (
            filtered.groupby("Review Date")
            .size()
            .reset_index(name="Reviews")
            .sort_values("Review Date")
        )

        fig = px.line(
            daily,
            x="Review Date",
            y="Reviews",
            markers=True,
            text="Reviews"
        )

        fig.update_traces(
            line=dict(color=GOLD, width=3),
            marker=dict(size=10, color=LIGHT_GOLD),
            textposition="top center"
        )

        fig.update_layout(
            title="Daily Review Trend",
            xaxis_title="Review Date",
            yaxis_title="Number of Reviews"
        )

        st.plotly_chart(
            premium_chart(fig, 430),
            use_container_width=True,
            key="daily_trend"
        )

        st.markdown("### Daily Sentiment Trend")

        daily_sentiment = (
            filtered.groupby(["Review Date", "sentiment"])
            .size()
            .reset_index(name="Reviews")
        )

        fig = px.bar(
            daily_sentiment,
            x="Review Date",
            y="Reviews",
            color="sentiment",
            barmode="stack",
            color_discrete_map=COLORS
        )

        fig.update_layout(title="Daily Sentiment Comparison")

        st.plotly_chart(
            premium_chart(fig, 400),
            use_container_width=True,
            key="daily_sentiment"
        )

        st.dataframe(daily, use_container_width=True, hide_index=True)

    else:
        st.info("No reviews available for the selected filters.")


# -----------------------------------
# CUSTOMER REVIEWS
# -----------------------------------
with reviews_tab:
    st.markdown("## ▤ CUSTOMER REVIEW EXPLORER")

    if total:
        review_data = filtered[
            [review_col, "score", "sentiment", "at"]
        ].copy()

        review_data.columns = [
            "Customer Review",
            "Rating",
            "Sentiment",
            "Review Date"
        ]

        review_data = review_data.sort_values(
            "Review Date",
            ascending=False
        )

        st.dataframe(
            review_data,
            use_container_width=True,
            hide_index=True
        )

        csv = review_data.to_csv(index=False).encode("utf-8-sig")

        st.download_button(
            "✦ DOWNLOAD FILTERED REVIEWS",
            data=csv,
            file_name="instagram_filtered_reviews.csv",
            mime="text/csv"
        )

        st.markdown("### Negative Review Explorer")

        negative_reviews = filtered[
            filtered["sentiment"] == "Negative"
        ]

        if len(negative_reviews):
            for _, row in negative_reviews.head(10).iterrows():
                with st.expander(
                    f"★ {row['score']} | {row['at']}"
                ):
                    st.write(row[review_col])
        else:
            st.info("No negative reviews in the current selection.")

    else:
        st.info("No reviews match your selected filters.")


# -----------------------------------
# BUSINESS INSIGHTS
# -----------------------------------

with business_tab:
    st.markdown("## ♛ BUSINESS INSIGHTS")
    st.caption("Instagram Review Analysis & Business Recommendations")

    insights_path = Path("business_insights.txt")
    recommendations_path = Path("business_recommendations.txt")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Analysis Findings")

        if insights_path.exists():
            insights = insights_path.read_text(encoding="utf-8")
            st.text(insights)
        else:
            st.warning("Business insights file not found.")

    with col2:
        st.markdown("### Recommendations")

        if recommendations_path.exists():
            recommendations = recommendations_path.read_text(encoding="utf-8")
            st.text(recommendations)
        else:
            st.warning("Business recommendations file not found.")

# -----------------------------------
# FOOTER
# -----------------------------------
st.markdown("---")

st.markdown("""
<div style="text-align:center;padding:20px;">
<div style="color:#D4AF37;letter-spacing:4px;
font-size:14px;font-weight:bold;">
✦ INSTAGRAM REVIEW INTELLIGENCE ✦
</div>
<p style="color:#888;font-size:12px;">
Python • NLP • Sentiment Analysis • Interactive Analytics
</p>
<p style="color:#B99A4A;font-size:11px;">
PREMIUM BLACK & GOLD EDITION
</p>
</div>
""", unsafe_allow_html=True)



