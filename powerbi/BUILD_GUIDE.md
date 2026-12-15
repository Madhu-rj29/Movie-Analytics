# Power BI dashboard build guide
1. Run `python main.py`, then in Power BI Desktop: Get data > Text/CSV > `movies_clean.csv` > Load.
2. Check types: year = whole number (Don't summarize); rating, budget, revenue = decimal.
3. Add the measures in `measures.dax`. Format ROI as percentage.
4. View > Themes > Browse > `theme.json`.
5. Build the page:

| Visual | Fields |
|---|---|
| 5 cards | Movie Count, Avg Rating, Revenue, ROI, Top Genre |
| Bar chart | genre / Revenue |
| Line chart | year / Revenue, Budget |
| Column chart | rating_band / Movie Count |
| Column chart | budget_band / ROI |
| Scatter | X: budget_musd, Y: revenue_musd, Details: title |
| Matrix | genre / Movie Count, Avg Rating, ROI |
| Slicers | year, genre, rating_band, budget_band |

6. Save as `Movie_Analytics.pbix`.
