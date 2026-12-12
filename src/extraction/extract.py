from pathlib import Path
import pandas as pd

def extract_reports(raw_dir: Path):
    frames = []
    errors = []

    for file_path in sorted(raw_dir.glob("*/*.xlsx")):
        try:
            df = pd.read_excel(
                file_path,
                sheet_name="Suivi_Fronts",
                engine="openpyxl",
            )
            df["source_file"] = file_path.name
            df["toarc_folder"] = file_path.parent.name
            frames.append(df)
        except Exception as exc:
            errors.append(f"{file_path}: {exc}")

    if not frames:
        return pd.DataFrame(), errors

    return pd.concat(frames, ignore_index=True), errors
