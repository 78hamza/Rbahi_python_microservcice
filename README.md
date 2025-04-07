# 📊 Rbahi

**Rbahi** means "my success" in moroccan arabic - and that is exactlyu ewhat this projec tis about.
Rbahi is a simple , smare, and accessible SAAS platfrom designed to helop **small and medium moroccan businesses** track, understand, and grow their sales through insightful ananluytcs and machine learning-powerrd forecasts.

---

## Project idea

Mnay mororccan local businessses - from grocery stroes to small cafes - do not have access to expensive business intelligence tools or the technical skills to analyze their sales data. Rbahi fills this gap by offering:
- a clean and easy interface to **enter daily sales**.
- visula dashboards to show key metrics and trends.
- sales forecasts pwered by simple , samrt machine llearning models

All in **darija-freindly** , **low-tech**, and **cost-free** setup for the user.

---

## impact 
### for business owners.
- make better decisions with real-teime sales insights \
- know whta products perform best,m and when 
- plan invnetroy iwth futrue demand predictions
- feel empowered without needing tech skills.

### for the local economy:
- encourage digital transformatin for small businesses
- boost local entrepeneruship with data-driven culture.
- create new tech-based support services for traditional markets.
### for morocco
- support national digitalizatino goals 
- encourage uouth innovation in tech-for-good
- build local solutions, in local language, for real needs

---

## Project featrues (MVP)

### technical :
- Manual sales entry
- upload csv sales data
- visual dashboard: totals, best products, sales trends
- sales prediction (basic ML: linear regression or ARIMA)
- export reports (PDF)

### Non-technical 
- simple user interface (streamlit, flask)
- arabic-friendly layout and labels 
- works offline or online
- ready for futur mobils integration

---

## Project structure:
rbahi/                      # Root folder of the project
├── app/                   # All application code lives here
│   ├── main.py            # Main entry point (Streamlit or Flask app)
│   ├── data/              # Folder for CSV files, local database, etc.
│   ├── models/            # Machine learning models (.pkl files, training scripts)
│   ├── utils/             # Helper functions (e.g., data cleaning, prediction)
│   ├── config/            # Configuration files (settings, constants)
│   └── static/            # Images, CSS, icons or other static resources
│
├── requirements.txt       # List of Python dependencies
├── README.md              # Project documentation (you're reading it!)
├── .gitignore             # Files/folders to ignore in version control (e.g. venv, .DS_Store)
└── setup.sh               # Optional setup script to initialize the project


---

## project roaddmap

### Phase 1: fondation 
- choose project name and goal ✅
- defing folder sutructure ✅
- build basic UI (stranmlit)
- manula sales entry + basic visualizaitions.

### phase 2: manchine learning integration 
- Predict futur sales based on past data.
- alert when a product is selling more or less than usual.

### phase 3: rela worls testing.
- test with 2-3 local shops or freinds businesses 
- collect feedbakc and iterate 

### phase 4: expansion
- add user autentication 
- add mobile freindly design
- deplot online (render / streamlit cloud)
- add billign for premium features

---

## inspiraiton

This project is inspired by:
- Moroccan small businesses trying to modernize
- Youth-led innovation in data science
- the belief that data should empower everyone, not just big companies

--- contact 

Built by **Hamza** - a moroccan physics student passionate about AI, data, and building teck that matters let's make moroccan tech shine.
