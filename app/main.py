import streamlit as st
import pandas as pd
import os
from models.train_model import train_sales_model
from models.predict import predict_next_days
import matplotlib.pyplot as plt
import io
import shutil




st.set_page_config(page_title = "Rbahi", layout = "wide")
# main header
st.title("📊 Rbahi - Your Sales Insights Dashboard")
st.markdown("Upload your sales data and get smart forecasts, trends, and presonalized summaries. ")

# add light custom css
st.markdown(
    """
    <style>
        .main{
            background-color:#f5f5f5};
            padding : 2rem;
        }
        .block-container{
            padding : 1rem 2rem;}
        h1, h2, h3{
        color:#1a1a1a;}
        .stButton>button{
            background-color: #4CAF50;
            color: white;
            padding: 8px 16px;
            border: none;
            border-radius: 80px;
            cursor: pointer;

        }
        .stButton>button:hover{
            background-color: #45a049;
            transition: ease-in-out 0.3s;
        }
        .stButton>button:active{
            background-color: #3e8e41;
        }
        .stButton>button:focus{
            outline: none;
        }
        .stButton>button:disabled{
            background-color: #ccc;
            cursor: not-allowed;
        }
        .stButton>button:disabled:hover{
            background-color: #ccc;
        }
    </style>
    """
, unsafe_allow_html=True)

# sidebare
# st.title("📂 Navigation")

st.markdown("[Your profile, comming soon]")




# st.write("welcome! upload your sales data (csv, excel) and get smart ofrecasts.")

# File uploader section
with st.container():
    st.header("📁 Upload Your Sales File")
    st.markdown("Upload your sales data in csv or excel then apply your filter to have best results.")
    
    uploaded_file = st.file_uploader("Upload you sales csv file", type=["csv", "xlsx"])
    if uploaded_file:

        file_existension = uploaded_file.name.split('.')[-1]
        file_path = f"app/data/sales.{file_existension}"

        os.makedirs(os.path.dirname(file_path), exist_ok= True)
        # save the uploaded file 
        with open(file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

        st.success("file uploaded successfully")


        # show uploaded data
        if uploaded_file.name.endswith('.csv'):
            df = pd.read_csv(uploaded_file)
            df['date'] = pd.to_datetime(df['date'])
        elif uploaded_file.name.endswith('.xlsx'):
            df = pd.read_excel(uploaded_file)
            df['date'] = pd.to_datetime(df['date'])
        else:
            st.error("❌ unsupported fiel format.")
            st.stop()


        st.subheader("uploaded data")
        st.dataframe(df)

        # -------------- filter section -------------------

        st.sidebar.subheader("Filter your data")

        # ensure date is datetime
        df['date'] = pd.to_datetime(df['date'])

        # date range selectore
        min_date = df['date'].min()
        max_date = df['date'].max()
        
        date_range = st.sidebar.date_input("Select Date Range", [min_date, max_date], min_value = min_date, max_value = max_date)


        # apply date filter 
        if len(date_range) == 2:
            start_date, end_date = pd.to_datetime(date_range[0]), pd.to_datetime(date_range[1])
            df = df[(df['date'] >= start_date) & (df['date'] <= end_date)]
        
        # product & region filter 
        if 'product' in df.columns:
            products = df['product'].unique()
            selected_products = st.sidebar.multiselect("Filter by product", products, default = products)
            df = df[df['product'].isin(selected_products)]

        if 'region' in df.columns:
            regions = df['region']
            selected_regions = st.sidebar.multiselect("Filter by regions", regions, default = regions)
            df = df[df['region'].isin(selected_regions)]
        
        # sales filter 
        st.markdown("### Filter by sales Range")

        # get min and max from current filtered data
        min_sales = float(df['total_sales'].min())
        max_sales = float(df['total_sales'].max())


        # add a slider for filtering saels

        sales_range = st.slider(
            "Select sales range",
            min_value = min_sales,
            max_value = max_sales,
            value = (min_sales, max_sales), 
            step = 10.0
        )

        # apply the filter after the date filter
        filtered_df = df[
            (df['total_sales'] >= sales_range[0]) & (df['total_sales'] <= sales_range[1])   
        ]

        # train the model

        if st.button("Train model & show forecast"):
            train_sales_model(file_path)

            predictions = predict_next_days()

            st.subheader("Forecast for next 7 days")
            st.dataframe(predictions)

            # download csv

            pred_file = predictions.to_csv(index=False).encode('utf-8')
            st.download_button(
                label = "⬇️ Download predictions csv", 
                data = pred_file,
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
        #     we will show the folowwing from the uploaded data:
        #     1. total sales
        #     2. average daily sales
        #     3. highest sales day
        #     4. lowes sales day
        #     thes insight will appear above the sales char, right after file uploaded
        # """
        # show the summary of the uploaded data
        with st.container():

            st.subheader("📌 Business summary")

            try:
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
            except KeyError as e:
                st.warning("f'Missing column: {e}. Please make sure you r file includes a total sales and date columns")

        with st.container():
            predictions = predict_next_days()
            st.subheader("📊 Sales Forecasting")
            st.write("The model will predict the next 7 days of sales based on the uploaded data.")
            fig, ax = plt.subplots()

            # plot past sales
            df['day'] = range(len(df))
            df['day'] = pd.to_datetime(df['day'])
            ax.plot(df['day'], df['total_sales'], label="Past sales", marker = 'o')

            # plot predictions
            future_days = list(range(len(df), len(df) + len(predictions)))
            ax.plot(future_days, predictions['predicted sales'], label="Forecast", marker='x')

            ax.set_xlabel("Day")
            ax.set_ylabel("Sales")
            ax.legend()
            st.pyplot(fig)

        


    else:
        os.makedirs("app/data/demo_data", exist_ok = True)

        file_path2 = "app/data/demo_data/sales_demo.csv"
        
        folder = os.path.dirname(file_path2)
        os.makedirs(folder, exist_ok = True)
        
        if os.path.isdir(file_path2):
            shutil.rmtree(file_path2)
        st.info("👈 please upload your sales csv to get started.")
        if st.button("try demo with sample data"):
        # demo data from user without a file
            demo_data = pd.DataFrame({
                'date': pd.date_range("2025-03-01", periods=10), 
                'total_prics': [240, 300, 270, 320, 310, 400, 390, 410, 380, 450]
                })
            # demo_data.to_csv(file_path2, index=False)
            st.subheader("Demo Data")
            st.dataframe(demo_data)

            # save demo data to file_path for consistency 
            demo_data.to_csv(file_path2, index=False)

            # plot the demo file 
            fig, ax = plt.subplots()
            ax.plot(demo_data.index, demo_data['total_prics'])
            ax.set_xlabel("Day")
            ax.set_ylabel("Sales")
            ax.legend()
            st.pyplot(fig)


