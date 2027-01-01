# Invoice Reporting API

## 1. Project Overview

The Invoice Reporting API is a Python-based REST API developed using FastAPI. It processes invoice CSV data and provides customer-wise invoice summaries.

## 2. Technologies Used

- Python
- FastAPI
- Pandas
- Uvicorn
- CSV

## 3. Project Structure

```text
Reporting_API/
│
├── input/
│   ├── practice-data.csv
│   ├── data-dictionary.csv
│   └── mock-input.json
│
├── output/
├── logs/
├── tests/
│
├── app.py
├── requirements.txt
└── README.md
```

## 4. API Endpoints

### Home
- Method: GET
- Endpoint: `/`
- Purpose: Checks whether the API is running.

### Customer Summary
- Method: GET
- Endpoint: `/customers`
- Purpose: Returns invoice summaries for all customers.

### Individual Customer Report
- Method: GET
- Endpoint: `/customers/{customer_code}`
- Purpose: Returns the invoice summary for a particular customer.

## 5. Installation

Install the required packages:

```bash
python -m pip install -r requirements.txt
```

## 6. Running the Application

Run the following command:

```bash
python -m uvicorn app:app --reload
```

Open the API documentation:

`http://127.0.0.1:8000/docs`

## 7. Validation Testing

| Test Case | Expected Result | Observed Result |
|---|---|---|
| Customer Summary | Customer-wise summary | API returned output |
| Valid Customer | Customer report | API returned output |
| Invalid Customer | 404 Customer not found | 404 received |
| Missing CSV | 500 Input CSV file not found | 500 received |

## 8. Assumptions

- The input file is `input/practice-data.csv`.
- The API reads invoice data from the CSV file.
- The current implementation interprets `tax_rate` as a percentage.
- Customer codes are treated as strings.
- Missing or invalid input data returns an error.

## 9. Limitations

- The API currently reads data from a local CSV file.
- It does not use a database.
- It does not provide authentication.
- It is intended for practice and internship demonstration.

## 10. Conclusion

The Invoice Reporting API successfully exposes customer-wise invoice reporting through REST API endpoints. FastAPI and Pandas are used to process invoice data and return structured JSON responses.