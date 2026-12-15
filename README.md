# Movie Analytics (Entertainment)
Analyzes movies by genre, rating, budget, revenue and year.

**The bundled data is synthetic (fictional titles).** Findings are demonstrations, not market facts.

## Run
    pip install -r requirements.txt
    python main.py
    python main.py --input your_movies.csv   # your own data

## Outputs
- `outputs/Movie_Dashboard.xlsx`: KPIs, breakdown tables (formulas) and charts
- `outputs/dashboard.png`: Matplotlib dashboard
- `outputs/summary_*.csv`: genre, year, rating and budget summaries
- `powerbi/`: clean CSV, DAX measures, theme and build guide (the .pbix is built by you)

## Input columns
movie_id, title, genre (one per movie), year, rating (0-10), budget_musd, revenue_musd

## Rules
Duplicates (by movie_id) removed; rows missing budget, revenue, genre or year dropped;
missing ratings filled with the genre median. ROI = (revenue - budget) / budget.
Top Genre = highest total revenue. Excel formulas follow edits to existing Data rows;
rerun `main.py` after adding rows.
