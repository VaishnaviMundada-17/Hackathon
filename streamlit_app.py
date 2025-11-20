import streamlit as st
import pandas as pd
import plotly.express as px

# ----------------------------------------------------
# PAGE CONFIGURATION
# ----------------------------------------------------
st.set_page_config(
    page_title="Smart Data Explorer",
    page_icon="📊",
    layout="wide"
)

# ----------------------------------------------------
# HEADER
# ----------------------------------------------------
st.markdown("""
    <h1 style="text-align:center; color:#4CAF50;">
        📊 Smart Data Explorer Dashboard
    </h1>
    <p style="text-align:center; font-size:18px;">
        Upload your dataset and explore beautiful visual insights instantly
    </p>
""", unsafe_allow_html=True)

st.write("---")

# ----------------------------------------------------
# SIDEBAR
# ----------------------------------------------------
st.sidebar.header("⚙️ Dashboard Settings")

uploaded_file = st.sidebar.file_uploader("Upload CSV File", type=["csv"])

chart_type = st.sidebar.selectbox(
    "Select Visualization Type",
    ["Line Chart", "Bar Chart", "Scatter Plot", "Pie Chart"]
)

# ----------------------------------------------------
# MAIN APPLICATION LOGIC
# ----------------------------------------------------
if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.success("✅ File uploaded successfully!")

    # Show preview
    st.subheader("📁 Data Preview")
    st.dataframe(df.head())

    st.write("---")

    # Chart Controls
    st.sidebar.subheader("📌 Select Columns")
    columns = df.columns.tolist()

    if len(columns) < 2:
        st.error("⚠️ Your dataset must have at least 2 columns for visualization.")
    else:
        x_axis = st.sidebar.selectbox("X Axis", columns)
        y_axis = st.sidebar.selectbox("Y Axis", columns)

        st.subheader("📈 Visualization")

        # ----------------------------------------------------
        # VISUALIZATION OPTIONS
        # ----------------------------------------------------
        if chart_type == "Line Chart":
            fig = px.line(df, x=x_axis, y=y_axis, title=f"{y_axis} over {x_axis}")
            st.plotly_chart(fig, use_container_width=True)

        elif chart_type == "Bar Chart":
            fig = px.bar(df, x=x_axis, y=y_axis, title=f"{y_axis} by {x_axis}")
            st.plotly_chart(fig, use_container_width=True)

        elif chart_type == "Scatter Plot":
            fig = px.scatter(df, x=x_axis, y=y_axis, title=f"{y_axis} vs {x_axis}")
            st.plotly_chart(fig, use_container_width=True)

        elif chart_type == "Pie Chart":
            fig = px.pie(df, names=x_axis, values=y_axis, title="Pie Chart Distribution")
            st.plotly_chart(fig, use_container_width=True)

        st.write("---")

        # ----------------------------------------------------
        # STATISTICS SECTION
        # ----------------------------------------------------
        st.subheader("📊 Statistical Summary")
        st.write(df.describe())

else:
    st.info("📂 Upload a CSV file from the sidebar to begin.")

# ----------------------------------------------------
# FOOTER
# ----------------------------------------------------
st.write("---")
st.markdown(
    """
    <p style='text-align:center; color:grey;'>
        Built with ❤️ using Streamlit, Pandas & Plotly
    </p>
    """,
    unsafe_allow_html=True
)
