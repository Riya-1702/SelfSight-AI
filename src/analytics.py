
import pandas as pd
import plotly.express as px


class ShelfAnalytics:

    def detection_chart(self, detected_counts):

        data = pd.DataFrame(
            list(detected_counts.items()),
            columns=["Product Category", "Detected Count"]
        )

        if data.empty:
            return None

        fig = px.bar(
            data,
            x="Product Category",
            y="Detected Count",
            title="Detected Products by Category",
            text="Detected Count",
            color="Product Category"
        )

        fig.update_layout(
            template="plotly_white",
            showlegend=False
        )

        return fig

    def inventory_chart(self, inventory_report):

        fig = px.bar(
            inventory_report,
            x="Product",
            y=["Shelf Count", "Reorder Level"],
            barmode="group",
            title="Shelf Quantity vs Reorder Level"
        )

        fig.update_layout(
            template="plotly_white",
            xaxis_title="Product",
            yaxis_title="Number of Units"
        )

        return fig

    def stock_status_chart(self, inventory_report):

        status_data = (
            inventory_report["Status"]
            .value_counts()
            .reset_index()
        )

        status_data.columns = ["Status", "Count"]

        fig = px.pie(
            status_data,
            names="Status",
            values="Count",
            title="Inventory Stock Status",
            hole=0.4
        )

        fig.update_layout(template="plotly_white")

        return fig

    def demand_chart(self, forecast):

        chart_data = forecast.copy()

        chart_data["Date"] = pd.to_datetime(
            chart_data["Date"]
        )

        fig = px.line(
            chart_data,
            x="Date",
            y="Predicted Demand",
            markers=True,
            title="Future Product Demand"
        )

        fig.update_layout(
            template="plotly_white",
            xaxis_title="Date",
            yaxis_title="Predicted Units"
        )

        return fig
