
from fastapi import FastAPI, HTTPException
import pandas as pd
from pathlib import Path

app = FastAPI(title="Invoice Reporting API")

BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "input" / "practice-data.csv"


def load_data():
    if not INPUT_FILE.exists():
        raise HTTPException(
            status_code=500,
            detail="Input CSV file not found"
        )

    try:
        df = pd.read_csv(INPUT_FILE, dtype={
            "invoice_id": str,
            "customer_code": str
        })

        if df.empty:
            raise HTTPException(
                status_code=400,
                detail="Input CSV is empty"
            )

        required_columns = [
            "invoice_id", "date", "customer_code",
            "quantity", "unit_price", "tax_rate"
        ]

        if not all(col in df.columns for col in required_columns):
            raise HTTPException(
                status_code=400,
                detail="Required columns are missing"
            )

        for col in ["quantity", "unit_price", "tax_rate"]:
            df[col] = pd.to_numeric(df[col], errors="raise")

        if df.isnull().any().any():
            raise HTTPException(
                status_code=400,
                detail="Input contains missing values"
            )

        return df

    except HTTPException:
        raise
    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Invalid input data"
        )


@app.get("/")
def home():
    return {"message": "Invoice Reporting API is running"}


@app.get("/customers")
def customer_summary():
    df = load_data()

    df["subtotal"] = df["quantity"] * df["unit_price"]
    df["tax_amount"] = df["subtotal"] * df["tax_rate"] / 100
    df["total_amount"] = df["subtotal"] + df["tax_amount"]

    summary = df.groupby("customer_code").agg(
        invoice_count=("invoice_id", "count"),
        total_quantity=("quantity", "sum"),
        subtotal=("subtotal", "sum"),
        tax_amount=("tax_amount", "sum"),
        total_amount=("total_amount", "sum")
    ).reset_index()

    return summary.round(2).to_dict(orient="records")


@app.get("/customers/{customer_code}")
def customer_report(customer_code: str):
    df = load_data()

    df = df[df["customer_code"] == customer_code]

    if df.empty:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    df["subtotal"] = df["quantity"] * df["unit_price"]
    df["tax_amount"] = df["subtotal"] * df["tax_rate"] / 100
    df["total_amount"] = df["subtotal"] + df["tax_amount"]

    return {
        "customer_code": customer_code,
        "invoice_count": int(len(df)),
        "total_quantity": int(df["quantity"].sum()),
        "subtotal": round(float(df["subtotal"].sum()), 2),
        "tax_amount": round(float(df["tax_amount"].sum()), 2),
        "total_amount": round(float(df["total_amount"].sum()), 2)
    }
