RETAILPULSE AI — MODIFIED PROJECT

This project keeps the original dashboard/project structure while changing:
- Project branding/theme: NeuroForecast AI -> RetailPulse AI
- Dashboard visual accent theme
- Input sales/demand values (deterministically rescaled)
- Dates shifted to a newer period
- Store IDs shifted
- Product-family labels changed to a different retail-category theme
- KPI values recalculated from the modified datasets
- Model error metrics rescaled consistently

MAIN FILES
- app.py                         Streamlit dashboard
- RetailPulse_AI.ipynb           Notebook with the original forecasting workflow/structure
- RetailPulse_PowerBI_Sales.csv  Dashboard historical/forecast data
- final_daily_demand_forecast.csv
- final_store_category_forecast.csv
- model_performance_comparison.csv
- RetailPulse_Dashboard_KPIs.csv
- requirements.txt

RUN
1. Open this folder in VS Code.
2. Install dependencies:
   pip install -r requirements.txt
3. Run:
   streamlit run app.py

NOTE
The notebook retains the original workflow structure and expects its raw training/supporting datasets
(stores.csv, transactions.csv, holidays_events.csv, oil.csv, train.csv) under its configured data folder.
Those raw source files were not among the files uploaded in this chat, so they were not fabricated.
The supplied dashboard/output CSVs are self-contained for app.py.
