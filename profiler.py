import pandas as pd


MAX_FILE_SIZE_BYTES = 50 * 1024 * 1024  # 50MB


def profile_csv(df: pd.DataFrame) -> dict:
    """Profile a DataFrame and return a structured summary dict."""
    total_rows = len(df)
    total_columns = len(df.columns)

    columns = []
    for col in df.columns:
        series = df[col]
        null_count = int(series.isna().sum())
        null_pct = round(null_count / total_rows * 100, 2) if total_rows > 0 else 0.0
        unique_count = int(series.nunique(dropna=True))
        sample_values = series.dropna().head(3).tolist()
        # Ensure sample values are JSON-serializable
        sample_values = [v if not hasattr(v, "item") else v.item() for v in sample_values]

        columns.append({
            "name": col,
            "dtype": str(series.dtype),
            "null_count": null_count,
            "null_pct": null_pct,
            "unique_count": unique_count,
            "sample_values": sample_values,
        })

    duplicate_rows = int(df.duplicated().sum())

    numeric_summary = {}
    for col in df.select_dtypes(include="number").columns:
        series = df[col].dropna()
        if len(series) > 0:
            numeric_summary[col] = {
                "min": round(float(series.min()), 4),
                "max": round(float(series.max()), 4),
                "mean": round(float(series.mean()), 4),
                "std": round(float(series.std()), 4) if len(series) > 1 else 0.0,
            }

    return {
        "total_rows": total_rows,
        "total_columns": total_columns,
        "columns": columns,
        "duplicate_rows": duplicate_rows,
        "numeric_summary": numeric_summary,
    }
