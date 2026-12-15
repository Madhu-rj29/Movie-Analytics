"""Excel dashboard: live formulas over the Data sheet, plus native charts."""
from openpyxl import Workbook
from openpyxl.chart import BarChart, Reference
from openpyxl.styles import Alignment, Font, PatternFill

COLS = ["movie_id", "title", "genre", "year", "rating", "budget_musd", "revenue_musd",
        "rating_band", "budget_band"]
HEAD = PatternFill("solid", fgColor="1F3A5F")
WHITE = Font(name="Arial", bold=True, color="FFFFFF")

def header(ws, row, values):
    for i, v in enumerate(values, 1):
        c = ws.cell(row, i, v); c.font = WHITE; c.fill = HEAD

def build(df, path):
    wb = Workbook(); d = wb.active; d.title = "Dashboard"; data = wb.create_sheet("Data")
    header(data, 1, COLS)
    for row in df[COLS].itertuples(index=False):
        data.append(list(row))
    data.freeze_panes = "A2"; data.auto_filter.ref = data.dimensions
    n = len(df) + 1
    rng = lambda col: f"Data!${col}$2:${col}${n}"
    genre, year, rating, bud, rev = map(rng, "CDEFG")

    d["A1"] = "Movie Analytics Dashboard"; d["A1"].font = Font(name="Arial", bold=True, size=18)
    d["A2"] = "Source: see Data sheet. Money in $ millions. ROI = (revenue - budget) / budget."
    header(d, 4, ["Movie Count", "Avg Rating", "Revenue ($M)", "ROI", "Top Genre"])
    start, blocks = 8, []
    sections = [("Genre", genre, sorted(df.genre.unique())),
                ("Year", year, sorted(int(x) for x in df.year.unique())),
                ("Rating band", rng("H"), [b for b in ["<5", "5-6", "6-7", "7-8", "8+"] if b in set(df.rating_band)]),
                ("Budget band", rng("I"), ["Low (<30M)", "Mid (30-100M)", "High (100M+)"])]
    for name, key, items in sections:
        header(d, start, [name, "Movies", "Avg Rating", "Budget ($M)", "Revenue ($M)", "ROI"])
        for r, item in enumerate(items, start + 1):
            # exact-match criterion: stops "<5" being read as "less than 5"
            crit = f'"="&$A{r}' if name == "Rating band" else f"$A{r}"
            for c, v in enumerate([item, f"=COUNTIFS({key},{crit})",
                    f"=IFERROR(AVERAGEIFS({rating},{key},{crit}),0)",
                    f"=SUMIFS({bud},{key},{crit})", f"=SUMIFS({rev},{key},{crit})",
                    f"=IFERROR((E{r}-D{r})/D{r},0)"], 1):
                d.cell(r, c, v)
            for c, fmt in zip("CDEF", ["0.00", "#,##0", "#,##0", "0.0%"]):
                d[f"{c}{r}"].number_format = fmt
        blocks.append((name, start, start + len(items)))
        start += len(items) + 3

    g1, g2 = blocks[0][1] + 1, blocks[0][2]
    values = [f"=COUNTA({rng('A')})", f"=AVERAGE({rating})", f"=SUM({rev})",
              f"=(SUM({rev})-SUM({bud}))/SUM({bud})",
              f"=INDEX(A{g1}:A{g2},MATCH(MAX(E{g1}:E{g2}),E{g1}:E{g2},0))"]
    for i, (v, fmt) in enumerate(zip(values, ["#,##0", "0.00", "#,##0", "0.0%", "@"]), 1):
        c = d.cell(5, i, v); c.number_format = fmt if fmt != "@" else "General"
        c.font = Font(name="Arial", bold=True, size=16); c.alignment = Alignment(horizontal="center")

    for (name, top, end), col, title in zip(blocks, [5, 5, 2, 6],
            ["Revenue by Genre ($M)", "Revenue by Year ($M)", "Movies by Rating", "ROI by Budget"]):
        ch = BarChart(); ch.title = title; ch.legend = None; ch.roundedCorners = False
        ch.add_data(Reference(d, min_col=col, min_row=top, max_row=end), titles_from_data=True)
        ch.set_categories(Reference(d, min_col=1, min_row=top + 1, max_row=end))
        ch.title.overlay = False; ch.x_axis.delete = False; ch.y_axis.delete = False
        ch.width, ch.height = 18, 7.5
        d.add_chart(ch, f"H{4 + 16 * [b[0] for b in blocks].index(name)}")
    for col, w in zip("ABCDE", [18, 14, 18, 16, 18]):
        d.column_dimensions[col].width = w
    d.column_dimensions["F"].width = 10
    for col in "ABCDEFGHI":
        data.column_dimensions[col].width = 28 if col == "B" else 15
    wb.save(path)
