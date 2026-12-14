import os
import io
import hashlib

import streamlit as st
import pandas as pd

from src.detector import ShelfDetector
from src.inventory import InventoryManager
from src.forecasting import DemandForecaster
from src.analytics import ShelfAnalytics
from src.database import ShelfDatabase


# ====================================================
# PAGE CONFIGURATION
# ====================================================

st.set_page_config(
    page_title="ShelfSight AI",
    page_icon="🛒",
    layout="wide"
)


# ====================================================
# LOAD MODULES
# ====================================================

@st.cache_resource
def load_detector():
    return ShelfDetector()


@st.cache_resource
def load_inventory():
    return InventoryManager()


@st.cache_resource
def load_forecaster():
    return DemandForecaster()


@st.cache_resource
def load_analytics():
    return ShelfAnalytics()


@st.cache_resource
def load_database():
    return ShelfDatabase()


detector = load_detector()
inventory_manager = load_inventory()
forecaster = load_forecaster()
analytics = load_analytics()
database = load_database()


# ====================================================
# SESSION STATE INITIALIZATION
# ====================================================

defaults = {
    "inventory_report": None,
    "detected_counts": {},
    "total_objects": 0,
    "saved_report_key": None,
    "history": None,
    "analyzed_image_key": None,
    "output_image": None,
    "image_name": None,
    "forecast_result": None,
    "forecast_product": None,
    "forecast_days_used": None,
    "forecast_error": None,
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ====================================================
# HEADER
# ====================================================

st.title("🛒 ShelfSight AI")

st.subheader(
    "AI-Based Smart Inventory and Shelf Monitoring"
)

st.write(
    "An intelligent retail monitoring system using "
    "Computer Vision and Machine Learning."
)

st.divider()


# ====================================================
# 1. PRODUCT DETECTION AND INVENTORY MONITORING
# ====================================================

st.header("📸 1. Shelf Detection & Inventory Monitoring")

uploaded_file = st.file_uploader(
    "Upload a supermarket shelf image",
    type=["jpg", "jpeg", "png"],
    key="shelf_image_uploader"
)

if uploaded_file is not None:

    os.makedirs("assets", exist_ok=True)

    image_bytes = uploaded_file.getvalue()
    image_key = hashlib.sha256(image_bytes).hexdigest()

    # Run detection only when a new image is uploaded.
    if st.session_state.analyzed_image_key != image_key:

        image_path = "assets/uploaded_shelf.jpg"

        with open(image_path, "wb") as file:
            file.write(image_bytes)

        try:
            with st.spinner("Detecting products using YOLO..."):

                output_image, detected_counts, total_objects = (
                    detector.detect_objects(image_path)
                )

                inventory_report = inventory_manager.check_inventory(
                    detected_counts
                )

            st.session_state.output_image = output_image
            st.session_state.detected_counts = detected_counts
            st.session_state.total_objects = total_objects
            st.session_state.inventory_report = inventory_report
            st.session_state.analyzed_image_key = image_key
            st.session_state.image_name = uploaded_file.name

            # A new image needs a new database save.
            st.session_state.saved_report_key = None

        except Exception as error:
            st.error(f"Could not analyse the image: {error}")

    # Display saved analysis for the currently uploaded image.
    if (
        st.session_state.inventory_report is not None
        and st.session_state.analyzed_image_key == image_key
    ):

        output_image = st.session_state.output_image
        detected_counts = st.session_state.detected_counts
        total_objects = st.session_state.total_objects
        inventory_report = st.session_state.inventory_report

        # ---------------- DETECTION RESULTS ----------------

        col1, col2 = st.columns(2)

        with col1:
            st.image(
                output_image,
                channels="BGR",
                caption="YOLO Product Detection",
                use_container_width=True
            )

        with col2:
            st.metric(
                "Total Products Detected",
                total_objects
            )

            st.subheader("Detected Categories")

            if detected_counts:
                for name, count in detected_counts.items():
                    st.write(f"**{name.capitalize()}**: {count}")
            else:
                st.info("No supported objects were detected.")

        st.divider()

        # ---------------- INVENTORY REPORT ----------------

        st.subheader("📦 Inventory Report")

        low_stock_items = inventory_report[
            inventory_report["Status"] == "Low Stock"
        ]

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Product Categories",
            len(inventory_report)
        )

        col2.metric(
            "Low Stock Categories",
            len(low_stock_items)
        )

        col3.metric(
            "Sufficient Stock",
            len(inventory_report) - len(low_stock_items)
        )

        st.dataframe(
            inventory_report,
            use_container_width=True,
            hide_index=True
        )

        # ---------------- SAVE TO DATABASE ----------------

        st.subheader("💾 Save Inventory Report")

        if st.session_state.saved_report_key == image_key:

            st.success("This inventory report is already saved.")

        else:

            if st.button(
                "Save Report to Database",
                key="save_inventory_report"
            ):

                database.save_report(
                    inventory_report,
                    uploaded_file.name
                )

                st.session_state.saved_report_key = image_key
                st.session_state.history = None

                st.success(
                    "Inventory report saved successfully!"
                )

        st.divider()

        # ---------------- INVENTORY ANALYTICS ----------------

        st.subheader("📊 Inventory Analytics")

        chart1, chart2 = st.columns(2)

        with chart1:
            detection_fig = analytics.detection_chart(
                detected_counts
            )

            if detection_fig is not None:
                st.plotly_chart(
                    detection_fig,
                    use_container_width=True
                )

        with chart2:
            status_fig = analytics.stock_status_chart(
                inventory_report
            )

            if status_fig is not None:
                st.plotly_chart(
                    status_fig,
                    use_container_width=True
                )

        inventory_fig = analytics.inventory_chart(
            inventory_report
        )

        if inventory_fig is not None:
            st.plotly_chart(
                inventory_fig,
                use_container_width=True
            )

        # ---------------- LOW STOCK ALERTS ----------------

        st.subheader("⚠️ Low Stock Alerts")

        if not low_stock_items.empty:

            for _, item in low_stock_items.iterrows():
                st.warning(
                    f"{item['Product']}: "
                    f"{item['Shelf Count']} visible units "
                    f"(Reorder level: {item['Reorder Level']})"
                )

        else:
            st.success("No low-stock categories detected.")

else:

    st.info(
        "Upload a shelf image to view product detection "
        "and inventory monitoring results."
    )


st.divider()


# ====================================================
# 2. MACHINE LEARNING DEMAND FORECASTING
# ====================================================

st.header("📈 2. AI Demand Forecasting")

st.write(
    "Random Forest Regression predicts future product "
    "demand using historical sales records."
)

available_products = sorted(
    forecaster.data["product"].dropna().unique().tolist()
)

if available_products:

    selected_product = st.selectbox(
        "Select a product for demand prediction",
        available_products,
        key="forecast_product_selector"
    )

    # Default is 7 days. The key keeps the selected value
    # when Streamlit reruns the app after user interaction.
    forecast_days = st.slider(
        "Forecast period (days)",
        min_value=3,
        max_value=14,
        value=7,
        step=1,
        key="forecast_days_slider"
    )

    st.caption(
        f"Selected forecast period: **{forecast_days} days**"
    )

    if st.button(
        "Generate Demand Forecast",
        key="generate_forecast_button"
    ):

        try:
            with st.spinner(
                f"Generating {forecast_days}-day demand forecast..."
            ):

                forecast = forecaster.forecast_demand(
                    product=selected_product,
                    days=forecast_days
                )

            # Store forecast so it remains visible after reruns.
            st.session_state.forecast_result = forecast
            st.session_state.forecast_product = selected_product
            st.session_state.forecast_days_used = forecast_days
            st.session_state.forecast_error = None

        except Exception as error:
            st.session_state.forecast_result = None
            st.session_state.forecast_error = str(error)

    if st.session_state.forecast_error:
        st.error(st.session_state.forecast_error)

    forecast = st.session_state.forecast_result

    if forecast is not None:

        # Explain when the displayed forecast differs from
        # the current slider selection.
        if (
            st.session_state.forecast_product != selected_product
            or st.session_state.forecast_days_used != forecast_days
        ):
            st.info(
                "Your selection has changed. Click "
                "**Generate Demand Forecast** to update the results."
            )

        else:

            st.success(
                f"{forecast_days}-day forecast generated successfully!"
            )

        total_demand = int(
            forecast["Predicted Demand"].sum()
        )

        average_demand = round(
            forecast["Predicted Demand"].mean(), 1
        )

        col1, col2 = st.columns(2)

        col1.metric(
            f"Predicted Demand ({st.session_state.forecast_days_used} days)",
            f"{total_demand} units"
        )

        col2.metric(
            "Average Daily Demand",
            f"{average_demand} units"
        )

        # Forecast table
        st.subheader("Forecast Results")

        st.dataframe(
            forecast,
            use_container_width=True,
            hide_index=True
        )

        # Demand chart
        st.subheader("📉 Demand Trend")

        demand_fig = analytics.demand_chart(forecast)

        if demand_fig is not None:
            st.plotly_chart(
                demand_fig,
                use_container_width=True
            )

else:

    st.warning(
        "No products found in the demand forecasting dataset."
    )


st.divider()


# ====================================================
# 3. DATABASE HISTORY AND EXCEL EXPORT
# ====================================================

st.header("🗄️ 3. Inventory History")

st.write(
    "View previously saved shelf monitoring reports "
    "and download inventory records."
)

if st.button(
    "Refresh Inventory History",
    key="refresh_inventory_history"
):
    st.session_state.history = database.get_history()


if st.session_state.history is not None:

    history = st.session_state.history

    if history.empty:

        st.info("No saved inventory reports found.")

    else:

        st.success(
            f"{len(history)} saved inventory records found."
        )

        st.dataframe(
            history,
            use_container_width=True,
            hide_index=True
        )

        # Prepare Excel workbook
        excel_buffer = io.BytesIO()

        with pd.ExcelWriter(
            excel_buffer,
            engine="openpyxl"
        ) as writer:

            history.to_excel(
                writer,
                sheet_name="Inventory History",
                index=False
            )

            # Include latest report if available
            if st.session_state.inventory_report is not None:

                st.session_state.inventory_report.to_excel(
                    writer,
                    sheet_name="Latest Inventory",
                    index=False
                )

        excel_buffer.seek(0)

        st.download_button(
            label="📥 Download Excel Report",
            data=excel_buffer.getvalue(),
            file_name="ShelfSight_Inventory_Report.xlsx",
            mime=(
                "application/vnd.openxmlformats-officedocument."
                "spreadsheetml.sheet"
            ),
            key="download_inventory_excel"
        )


st.divider()


# ====================================================
# FOOTER
# ====================================================

st.caption(
    "ShelfSight AI | Computer Vision + Machine Learning "
    "| Academic Prototype"
)
