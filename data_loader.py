
from typing import IO
import pandas as pd

from exceptions import DataValidationError, FileLoadError


REQUIRED_COLUMNS = {
    "order_id",
    "region",
    "return_status"
}


def validate_orders(df: pd.DataFrame) -> pd.DataFrame:
    """Validate and normalize retail order records."""

    if df.empty:
        raise DataValidationError("The uploaded dataset is empty.")

    missing = REQUIRED_COLUMNS - set(df.columns)

    if missing:
        raise DataValidationError(
            f"Missing required columns: {sorted(missing)}"
        )

    df = df.copy()

    for column in REQUIRED_COLUMNS:
        if df[column].isna().any():
            raise DataValidationError(
                f"Column '{column}' contains missing values."
            )

        df[column] = df[column].astype(str).str.strip()

        if (df[column] == "").any():
            raise DataValidationError(
                f"Column '{column}' contains empty values."
            )

    status_mapping = {
        "returned": "Returned",
        "not returned": "Not Returned",
        "not_returned": "Not Returned",
        "not-returned": "Not Returned"
    }

    normalized_status = (
        df["return_status"].str.lower().map(status_mapping)
    )

    if normalized_status.isna().any():
        invalid_values = (
            df.loc[normalized_status.isna(), "return_status"]
            .unique()
            .tolist()
        )

        raise DataValidationError(
            f"Invalid return status values: {invalid_values}"
        )

    df["return_status"] = normalized_status

    return df


def load_uploaded_data(uploaded_file: IO) -> pd.DataFrame:
    """Safely load an uploaded CSV file."""

    try:
        uploaded_file.seek(0)
        df = pd.read_csv(uploaded_file)

    except pd.errors.EmptyDataError as err:
        raise DataValidationError(
            "The uploaded CSV contains no data."
        ) from err

    except pd.errors.ParserError as err:
        raise DataValidationError(
            "The CSV file has an invalid structure."
        ) from err

    except UnicodeDecodeError as err:
        raise DataValidationError(
            "The CSV encoding could not be read."
        ) from err

    except OSError as err:
        raise FileLoadError(
            "Unable to access the uploaded file."
        ) from err

    return validate_orders(df)


def load_csv_path(file_path: str) -> pd.DataFrame:
    """Load a CSV file using a context manager."""

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            df = pd.read_csv(file)

    except FileNotFoundError as err:
        raise FileLoadError(
            f"Dataset not found: {file_path}"
        ) from err

    except pd.errors.EmptyDataError as err:
        raise DataValidationError(
            "The CSV file is empty."
        ) from err

    except pd.errors.ParserError as err:
        raise DataValidationError(
            "The CSV structure is invalid."
        ) from err

    except UnicodeDecodeError as err:
        raise DataValidationError(
            "The CSV encoding is invalid."
        ) from err

    return validate_orders(df)
