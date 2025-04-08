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
        st.info("👈 please upload your sales csv to get started.")