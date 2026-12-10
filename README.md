# Employee Data Analysis (Week 1 Day 5)

Visualisations and report built on cleaned, synthetic employee data.

## Folders
- `data/` cleaned data from Part 1
- `Task1/` notebook with five charts
- `Task2/` one-page summary and presentation notes
- `reports/` exported HTML report and figures
- `Bonus/` Streamlit page

## How to run
1. `python -m pip install -r requirements.txt`
2. Open `Task1/Task1.ipynb` and click **Run All**
3. Export the report: `python -m nbconvert --to html Task1/Task1.ipynb --output-dir reports --output report`
4. Run the web page: `python -m streamlit run Bonus/app.py`
