import streamlit as st
import sqlite3
import pandas as pd

st.set_page_config(
    page_title="Object Detection Dashboard",
    page_icon="📷",
    layout="wide"
)

st.title("Real-Time Object Detection Dashboard")
st.write("Analytics of objects detected using YOLO and OpenCV")


def load_data():
    conn = sqlite3.connect("object_detection.db")

    query = """
        SELECT
            id,
            object_name,
            object_count,
            detected_at
        FROM detections
        ORDER BY detected_at DESC
    """

    df = pd.read_sql_query(query, conn)
    conn.close()

    return df

df = load_data()

if df.empty:
    st.warning("No detection data available yet.")
    st.stop()

df["detected_at"] = pd.to_datetime(df["detected_at"])


total_detections = df["object_count"].sum()
unique_objects = df["object_name"].nunique()
total_records = len(df)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Total Objects Detected",
        int(total_detections)
    )

with col2:
    st.metric(
        "Unique Object Types",
        unique_objects
    )

with col3:
    st.metric(
        "Database Records",
        total_records
    )

st.subheader("Filter Detection Data")

object_list = ["All"] + sorted(
    df["object_name"].unique().tolist()
)

selected_object = st.selectbox(
    "Select Object",
    object_list
)

if selected_object == "All":
    filtered_df = df
else:
    filtered_df = df[
        df["object_name"] == selected_object
    ]

st.subheader("Object Detection Summary")

summary = (
    filtered_df
    .groupby("object_name")["object_count"]
    .sum()
    .sort_values(ascending=False)
)

st.bar_chart(summary)


st.subheader("Detection Timeline")

timeline = (
    filtered_df
    .set_index("detected_at")["object_count"]
)

st.line_chart(timeline)


st.subheader("Top Detected Objects")

top_objects = (
    df.groupby("object_name")["object_count"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)

st.bar_chart(top_objects)


st.subheader("Detection History")

st.dataframe(
    filtered_df,
    use_container_width=True
)

csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="📥 Download Detection Data as CSV",
    data=csv,
    file_name="object_detection_data.csv",
    mime="text/csv"
)


if st.button("Refresh Data"):
    st.rerun()
