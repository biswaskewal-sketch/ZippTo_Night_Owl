import streamlit as st
import pandas as pd
import altair as alt
from pathlib import Path

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="ZippTo | Night Owl Analytics",
    page_icon="🌙",
    layout="wide"
)

BASE_DIR = Path(__file__).parent
OUTPUT_DIR = BASE_DIR / "output"


# --------------------------------
# LOAD DATA
# --------------------------------

@st.cache_data
def load_data():

    data = {}

    files = {
        "gmv": "question2_net_gmv.csv",
        "night_share": "question3_night_share.csv",
        "aov": "question4_aov.csv",
        "delivery": "question5_on_time_delivery.csv",
        "experiment": "question_17_business_impact.csv",
        "day_night": "question_19_day_night_margin.csv",
        "city_margin": "question_19_city_margin.csv",
        "hour_margin": "question_19_hour_band_margin.csv"
    }

    for key, filename in files.items():

        path = OUTPUT_DIR / filename

        if not path.exists():
            raise FileNotFoundError(
                f"Missing file: {filename}"
            )

        data[key] = pd.read_csv(path)

    return data


try:
    data = load_data()

except Exception as error:
    st.error(f"Unable to load dashboard data: {error}")
    st.stop()


# --------------------------------
# HELPER FUNCTIONS
# --------------------------------

def money(value):
    return f"₹{value:,.2f}"


def money_lakh(value):
    return f"₹{value / 100000:.2f} L"


# --------------------------------
# HEADER
# --------------------------------

st.title("🌙 ZippTo – Night Owl Analytics")

st.subheader(
    "Business Performance & Contribution Margin Dashboard"
)

st.markdown(
    "An end-to-end analysis of customer behaviour, "
    "delivery performance, free-delivery experiments "
    "and night-time business profitability."
)

st.caption(
    "Analysis period for contribution margin: "
    "28 September – 23 November 2026"
)

st.divider()


# --------------------------------
# PREPARE METRICS
# --------------------------------

gmv_df = data["gmv"]
night_df = data["night_share"]
aov_df = data["aov"]
delivery_df = data["delivery"]
experiment_df = data["experiment"]
margin_df = data["day_night"]
city_df = data["city_margin"]
hour_df = data["hour_margin"]


total_orders = int(
    delivery_df.loc[
        delivery_df["metric"] == "Total orders with valid timing",
        "value"
    ].iloc[0]
)


total_net_gmv = gmv_df["Net_GMV"].sum()


night_orders = int(
    night_df.loc[
        night_df["Category"] == "Night",
        "Orders"
    ].iloc[0]
)


night_share = float(
    night_df.loc[
        night_df["Category"] == "Night",
        "Share_Percentage"
    ].iloc[0]
)


on_time_rate = float(
    delivery_df.loc[
        delivery_df["metric"] == "On-time delivery percentage",
        "value"
    ].iloc[0]
)


day = margin_df[
    margin_df["period"] == "Day"
].iloc[0]

night = margin_df[
    margin_df["period"] == "Night"
].iloc[0]


day_margin = day["total_contribution_margin"]
night_margin = night["total_contribution_margin"]


control = experiment_df[
    experiment_df["experiment_group"] == "control"
].iloc[0]


free = experiment_df[
    experiment_df["experiment_group"] == "free_delivery"
].iloc[0]


experiment_lift = (
    free["orders_per_user"] /
    control["orders_per_user"] - 1
) * 100


# --------------------------------
# KPI CARDS
# --------------------------------

st.header("📊 Business Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Delivered Orders",
    f"{total_orders:,}"
)

c2.metric(
    "Post-launch Net GMV",
    money_lakh(total_net_gmv)
)

c3.metric(
    "Night Order Share",
    f"{night_share:.2f}%"
)

c4.metric(
    "On-time Delivery",
    f"{on_time_rate:.2f}%"
)

st.divider()


# --------------------------------
# CITY REVENUE ANALYSIS
# --------------------------------

st.header("🏙️ City-wise Revenue Analysis")

# Read city names correctly from the CSV

gmv_chart = gmv_df.copy()

if "Unnamed: 0" in gmv_chart.columns:

    gmv_chart = gmv_chart.rename(
        columns={"Unnamed: 0": "City"}
    )

elif "City" not in gmv_chart.columns:

    gmv_chart = gmv_chart.reset_index()

    gmv_chart = gmv_chart.rename(
        columns={gmv_chart.columns[0]: "City"}
    )


# Clean chart data

gmv_chart["City"] = (
    gmv_chart["City"].astype(str)
)

gmv_chart["Net_GMV"] = pd.to_numeric(
    gmv_chart["Net_GMV"],
    errors="coerce"
)

gmv_chart = gmv_chart[
    ["City", "Net_GMV"]
].dropna()

gmv_chart = gmv_chart.sort_values(
    by="Net_GMV",
    ascending=False
)


left, right = st.columns(2)


with left:

    st.subheader("Net GMV by City")

    # Explicit Altair chart to avoid automatic
    # Streamlit chart encoding errors

    city_revenue_chart = alt.Chart(
        gmv_chart
    ).mark_bar().encode(

        x=alt.X(
            "City:N",
            title="City",
            sort="-y"
        ),

        y=alt.Y(
            "Net_GMV:Q",
            title="Net GMV (₹)"
        ),

        tooltip=[
            alt.Tooltip("City:N", title="City"),
            alt.Tooltip(
                "Net_GMV:Q",
                title="Net GMV",
                format=",.2f"
            )
        ]

    ).properties(
        height=350
    )

    st.altair_chart(
        city_revenue_chart,
        use_container_width=True
    )


with right:

    st.subheader("Night vs Day Orders")

    order_chart = night_df.set_index(
        "Category"
    )[["Orders"]]

    st.bar_chart(order_chart)


st.caption(
    "City GMV is based on post-launch city-level analysis. "
    "Night order share is based on the analysed order dataset."
)

st.divider()


# --------------------------------
# AVERAGE ORDER VALUE
# --------------------------------

st.header("🛒 Average Order Value")

aov_chart = aov_df.set_index(
    "Category"
)[["Average_Order_Value"]]

st.bar_chart(aov_chart)


night_aov = float(
    aov_df.loc[
        aov_df["Category"] == "Night",
        "Average_Order_Value"
    ].iloc[0]
)


day_aov = float(
    aov_df.loc[
        aov_df["Category"] == "Day",
        "Average_Order_Value"
    ].iloc[0]
)


a, b = st.columns(2)

a.metric(
    "Night AOV",
    money(night_aov)
)

b.metric(
    "Day AOV",
    money(day_aov)
)

st.divider()


# --------------------------------
# FREE DELIVERY EXPERIMENT
# --------------------------------

st.header("🧪 Free Delivery Experiment")

e1, e2, e3 = st.columns(3)


e1.metric(
    "Control Orders / User",
    f"{control['orders_per_user']:.4f}"
)


e2.metric(
    "Free Delivery Orders / User",
    f"{free['orders_per_user']:.4f}"
)


e3.metric(
    "Order Lift",
    f"{experiment_lift:.2f}%"
)


experiment_chart = experiment_df.set_index(
    "experiment_group"
)[["orders_per_user"]]


st.subheader("Orders per Assigned User")

st.bar_chart(experiment_chart)


st.markdown(
    f"""
    **Experiment insight:** The free-delivery group recorded
    {experiment_lift:.2f}% more night orders per assigned user
    than the control group.

    This demonstrates an increase in ordering activity,
    but does not by itself establish profitability.
    """
)

st.divider()


# --------------------------------
# CONTRIBUTION MARGIN ANALYSIS
# --------------------------------

st.header("💰 Contribution Margin Analysis")

m1, m2, m3 = st.columns(3)


m1.metric(
    "Day Contribution",
    money_lakh(day_margin)
)


m2.metric(
    "Night Contribution",
    money_lakh(night_margin)
)


m3.metric(
    "Combined Contribution",
    money_lakh(
        margin_df["total_contribution_margin"].sum()
    )
)


st.subheader("Day vs Night Contribution Margin")

margin_chart = margin_df.set_index(
    "period"
)[["total_contribution_margin"]]


st.bar_chart(margin_chart)


st.caption(
    "Contribution margin is after the rider, packaging "
    "and allocated store costs included in the analysis. "
    "It is not company-level net profit."
)

st.divider()


# --------------------------------
# CITY-WISE NIGHT PROFITABILITY
# --------------------------------

st.header("🌃 City-wise Night Profitability")

night_city = city_df[
    city_df["period"] == "Night"
].copy()


night_city = night_city.sort_values(
    "contribution_margin_per_order",
    ascending=False
)


city_margin_chart = night_city.set_index(
    "city"
)[["contribution_margin_per_order"]]


st.subheader(
    "Night Contribution Margin per Order (₹)"
)


st.bar_chart(city_margin_chart)


st.dataframe(
    night_city[
        [
            "city",
            "delivered_orders",
            "total_contribution_margin",
            "contribution_margin_per_order"
        ]
    ],
    hide_index=True,
    use_container_width=True
)

st.divider()


# --------------------------------
# HOURLY PROFITABILITY
# --------------------------------

st.header("⏰ Operating Hour Analysis")

hour_chart = hour_df.set_index(
    "hour_band"
)[["contribution_margin_per_order"]]


st.subheader(
    "Contribution Margin per Order by Time Period"
)


st.bar_chart(hour_chart)


st.dataframe(
    hour_df[
        [
            "hour_band",
            "delivered_orders",
            "total_contribution_margin",
            "contribution_margin_per_order"
        ]
    ],
    hide_index=True,
    use_container_width=True
)

st.divider()


# --------------------------------
# BUSINESS RECOMMENDATIONS
# --------------------------------

st.header("💡 Business Recommendations")


st.success(
    "Continue daytime operations and preserve the profitable "
    "22:00–23:00 delivery window."
)


st.warning(
    "Midnight operations (00:00–04:00) currently show "
    "negative contribution margins."
)


st.markdown("""
1. Review midnight operations in Gurugram and Hyderabad.
2. Improve night-time order density.
3. Investigate rider and store operating costs.
4. Test targeted night-time promotions.
5. Monitor contribution margin before expanding free delivery.
6. Improve delivery performance and investigate refunds.
""")


st.divider()


# --------------------------------
# FOOTER
# --------------------------------

st.caption(
    "ZippTo – Night Owl | Python • Pandas • Streamlit | "
    "End-to-End Data Analytics Project"
)