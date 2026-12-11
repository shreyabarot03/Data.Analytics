import pickle
from pathlib import Path
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.chart import BarChart, Reference


def main() -> None:
    input_path = Path("data/readings_monthly.xlsx")
    mae_output_path = Path("saved_artifacts/baseline_mae.xlsx")
    model_output_path = Path("models/baseline_model.pkl")

    mae_output_path.parent.mkdir(parents=True, exist_ok=True)
    model_output_path.parent.mkdir(parents=True, exist_ok=True)

    xls = pd.ExcelFile(input_path)
    df = pd.read_excel(xls, sheet_name=xls.sheet_names[0])

    # Pivot avg_daily_kwh by flat_id and month
    piv = df.pivot(index="flat_id", columns="month", values="avg_daily_kwh").sort_index()
    jan_feb_means = piv[["2026-01", "2026-02"]].mean(axis=1)

    rows = []
    for flat_id in piv.index:
        jan_val = round(float(piv.loc[flat_id, "2026-01"]), 2)
        feb_val = round(float(piv.loc[flat_id, "2026-02"]), 2)
        actual_mar = round(float(piv.loc[flat_id, "2026-03"]), 2)
        pred_mar = round(float(jan_feb_means.loc[flat_id]), 4)
        abs_err = round(abs(actual_mar - pred_mar), 4)
        rows.append({
            "flat_id": flat_id,
            "jan_avg_daily_kwh": jan_val,
            "feb_avg_daily_kwh": feb_val,
            "predicted_mar_avg_daily_kwh": pred_mar,
            "actual_mar_avg_daily_kwh": actual_mar,
            "absolute_error_kwh": abs_err,
        })

    eval_df = pd.DataFrame(rows)
    mae_value = round(float(eval_df["absolute_error_kwh"].mean()), 4)

    # Save baseline rule artifact with pickle
    model_artifact = {
        "model_name": "jan_feb_mean_baseline",
        "target_month": "2026-03",
        "feature_months": ["2026-01", "2026-02"],
        "rule": "predicted_2026_03_avg_daily_kwh = mean(avg_daily_kwh[2026-01], avg_daily_kwh[2026-02])",
        "flat_predictions": {r["flat_id"]: r["predicted_mar_avg_daily_kwh"] for r in rows},
        "global_fallback_mean": round(float(jan_feb_means.mean()), 4),
        "validation_mae": mae_value,
    }
    with open(model_output_path, "wb") as f:
        pickle.dump(model_artifact, f)

    # Build polished Excel workbook for MAE summary & per-flat evaluation
    wb = Workbook()

    header_fill = PatternFill(start_color="1B4332", end_color="1B4332", fill_type="solid")
    accent_fill = PatternFill(start_color="D8F3DC", end_color="D8F3DC", fill_type="solid")
    zebra_fill = PatternFill(start_color="F4F9F6", end_color="F4F9F6", fill_type="solid")
    header_font = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
    bold_font = Font(name="Calibri", size=11, bold=True, color="1A1A1A")
    body_font = Font(name="Calibri", size=11, color="1A1A1A")
    thin_border = Border(
        left=Side(style="thin", color="D9D9D9"),
        right=Side(style="thin", color="D9D9D9"),
        top=Side(style="thin", color="D9D9D9"),
        bottom=Side(style="thin", color="D9D9D9"),
    )

    # Tab 1: MAE_Summary
    ws_sum = wb.active
    ws_sum.title = "MAE_Summary"
    sum_headers = ["metric", "value", "unit", "target_month", "training_months", "flats_evaluated"]
    ws_sum.append(sum_headers)
    for c_idx in range(1, len(sum_headers) + 1):
        c = ws_sum.cell(row=1, column=c_idx)
        c.fill = header_fill
        c.font = header_font
        c.alignment = Alignment(horizontal="center", vertical="center")
        c.border = thin_border

    ws_sum.append([
        "Mean Absolute Error (MAE)",
        mae_value,
        "kWh/day",
        "2026-03",
        "2026-01, 2026-02",
        len(eval_df),
    ])
    for c_idx in range(1, 7):
        c = ws_sum.cell(row=2, column=c_idx)
        c.font = bold_font if c_idx in (1, 2) else body_font
        c.fill = accent_fill if c_idx == 2 else zebra_fill
        c.border = thin_border
        c.alignment = Alignment(horizontal="right" if c_idx in (2, 6) else "center")
        if c_idx == 2:
            c.number_format = "0.0000"

    ws_sum.freeze_panes = "A2"
    for c_idx, width in enumerate([28, 16, 14, 16, 20, 18], start=1):
        ws_sum.column_dimensions[get_column_letter(c_idx)].width = width

    # Tab 2: Flat_Predictions
    ws_det = wb.create_sheet(title="Flat_Predictions")
    det_headers = [
        "flat_id",
        "jan_avg_daily_kwh",
        "feb_avg_daily_kwh",
        "predicted_mar_avg_daily_kwh",
        "actual_mar_avg_daily_kwh",
        "absolute_error_kwh",
    ]
    ws_det.append(det_headers)
    for c_idx in range(1, len(det_headers) + 1):
        c = ws_det.cell(row=1, column=c_idx)
        c.fill = header_fill
        c.font = header_font
        c.alignment = Alignment(horizontal="center", vertical="center")
        c.border = thin_border

    for r_idx, r in enumerate(rows, start=2):
        ws_det.append([
            r["flat_id"],
            r["jan_avg_daily_kwh"],
            r["feb_avg_daily_kwh"],
            r["predicted_mar_avg_daily_kwh"],
            r["actual_mar_avg_daily_kwh"],
            r["absolute_error_kwh"],
        ])
        fill = zebra_fill if r_idx % 2 == 0 else PatternFill(fill_type=None)
        for c_idx in range(1, 7):
            c = ws_det.cell(row=r_idx, column=c_idx)
            c.font = body_font
            c.border = thin_border
            if fill.fill_type:
                c.fill = fill
            if c_idx == 1:
                c.alignment = Alignment(horizontal="center")
            else:
                c.alignment = Alignment(horizontal="right")
                c.number_format = "0.00" if c_idx in (2, 3, 5) else "0.0000"

    # Total / Average row with dynamic Excel AVERAGE formula for MAE
    avg_row = len(rows) + 2
    ws_det.cell(row=avg_row, column=1, value="Average / MAE").font = bold_font
    ws_det.cell(row=avg_row, column=1).alignment = Alignment(horizontal="center")
    for c_idx in range(2, 7):
        col_let = get_column_letter(c_idx)
        cell = ws_det.cell(row=avg_row, column=c_idx, value=f"=AVERAGE({col_let}2:{col_let}{avg_row - 1})")
        cell.font = bold_font
        cell.alignment = Alignment(horizontal="right")
        cell.number_format = "0.00" if c_idx in (2, 3, 5) else "0.0000"
    for c_idx in range(1, 7):
        c = ws_det.cell(row=avg_row, column=c_idx)
        c.fill = accent_fill
        c.border = thin_border

    ws_det.freeze_panes = "A2"
    ws_det.auto_filter.ref = f"A1:F{len(rows) + 1}"
    for c_idx, width in enumerate([15, 20, 20, 28, 25, 22], start=1):
        ws_det.column_dimensions[get_column_letter(c_idx)].width = width

    # Embed comparison chart in MAE_Summary
    chart = BarChart()
    chart.type = "col"
    chart.style = 10
    chart.title = "March 2026 Avg Daily kWh: Predicted vs. Actual by Flat"
    chart.y_axis.title = "Avg Daily kWh"
    chart.x_axis.title = "Flat ID"
    data_ref = Reference(ws_det, min_col=4, max_col=5, min_row=1, max_row=len(rows) + 1)
    cats_ref = Reference(ws_det, min_col=1, min_row=2, max_row=len(rows) + 1)
    chart.add_data(data_ref, titles_from_data=True)
    chart.set_categories(cats_ref)
    chart.width = 18
    chart.height = 10
    ws_sum.add_chart(chart, "A5")

    wb.save(mae_output_path)
    print(f"Baseline MAE (2026-03): {mae_value:.4f} kWh/day")
    print(f"Saved MAE report to {mae_output_path}")
    print(f"Saved pickled rule to {model_output_path}")


if __name__ == "__main__":
    main()
