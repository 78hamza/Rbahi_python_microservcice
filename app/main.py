import streamlit as st
import pandas as pd
import os
from models.train_model import train_sales_model
from models.predict import predict_next_days
import matplotlib.pyplot as plt
import io




st.set_page_config(page_title = "Rbahi", layout = "wide")
st.title("📊 Rbahi - Your Sales Insights Dashboard")

st.write("welcome! upload your sales data (csv, excel) and get smart ofrecasts.")

uploaded_file = st.file_uploader("Upload you sales csv file", type=["csv", "xlsx"])
if uploaded_file:
    # save the uploaded file 
    file_path = f"app/data/sales.{uploaded_file.name.split('.')[-1]}"
    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    st.success("file uploaded successfully")


    # show uploaded data
    if uploaded_file.name.endswith('.csv'):
        df = pd.read_csv(uploaded_file)
    elif uploaded_file.name.endswith('.xlsx'):
        df = pd.read_excel(uploaded_file)
    else:
        st.error("❌ unsupported fiel format.")
        st.stop()


    st.subheader("uploaded data")
    st.dataframe(df)

    # traikn the model

    if st.button("Train model & show forecast"):
        train_sales_model(file_path)
        predictions = predict_next_days()

        st.subheader("Forecast for next 7 days")
        st.dataframe(predictions)

        # download csv

        csv = predictions.to_csv(index=False).encode('utf-8')
        st.download_button(
            label = "⬇️ Download predictions csv", 
            data = csv,
            file_name = 'rbahi_predictions.csv',
            mime = 'text/csv',
        )
        excel_buffer = io.BytesIO()
        with pd.ExcelWriter(excel_buffer, engine='xlsxwriter') as writer:
            predictions.to_excel(writer, index=False, sheet_name='Forecast')
            # writer.save() # htis make an error because the there is no attribute in xlsxwriter
        excel_data = excel_buffer.getvalue()

        # what we will add now 
        # """
        #     we will show the folowwing from theei uploaded data:
        #     1. total sales
        #     2. average daily sales
        #     3. highest sales day
        #     4. lowes sales day
        #     thes insight will appear above the sales char, right after file uploaded
        # """
        st.subheader("📌 Business summary")

        total_sales = df['total_sales'].sum()
        average_sales = df['total_sales'].mean()
        highest_sales = df.loc[df['total_sales'].idxmax()]
        lowest_sales = df.loc[df['total_sales'].idxmin()]

        col1, col2, col3, col4 = st.columns(4)

        col1, col2, col3, col4 = st.columns(4)
        col1.metric("💰 Total Sales", f"{total_sales:,.2f} MAD")
        col2.metric("📈 Avg Daily Sales", f"{average_sales:,.2f} MAD")
        col3.metric("🏆 Best Day", f"{highest_sales['date'].date()}", f"{highest_sales['total_sales']} MAD")
        col4.metric("🫣 Worst Day", f"{lowest_sales['date'].date()}", f"{lowest_sales['total_sales']} MAD")

        # line chart 
        st.subheader("sales overview (past + Forecast)")
        fig, ax = plt.subplots()

        # plot past sales
        df['day'] = df.index
        ax.plot(df['day'], df['total_sales'], label="Past sales", marker = 'o')

        # plot predictions
        future_days = list(range(len(df), len(df) + len(predictions)))
        ax.plot(future_days, predictions['predicted sales'], label="Forecast", marker='x')

        ax.set_xlabel("Day")
        ax.set_ylabel("Sales")
        ax.legend()
        st.pyplot(fig)

        


else:
    file_path = "app/data/sales.csv"
    st.info("👈 please upload your sales csv to get started.")
    if st.button("try demo with sample data"):
    # demo data from user without a file
        demo_data = pd.DataFrame({
            'date': pd.date_range("2025-03-01", periods=10), 
            'total_prics': [240, 300, 270, 320, 310, 400, 390, 410, 380, 450]
            })
        st.subheader("Demo Data")
        st.dataframe(demo_data)

        # save demo data to file_path for consistency 
        demo_data.to_csv(file_path, index=False)

        # plot the demo file 
        fig, ax = plt.subplots()
        ax.plot(demo_data.index, demo_data['total_prics'])
        ax.set_xlabel("Day")
        ax.set_ylabel("Sales")
        ax.legend()
        st.pyplot(fig)
