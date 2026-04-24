from google.cloud import bigquery

def load_data():
    """
    Loads data from BigQuery with a LIMIT to avoid large scans
    """

    client = bigquery.Client()

    query = """
    SELECT * FROM `kpi-prediction-system.churn_dataset.customer_churn`
    LIMIT 10
    """

    df = client.query(query).to_dataframe()
    return df

if __name__ == "__main__":
    df = load_data()

    print("Shape of data:", df.shape)
    print("\nColumns:\n", df.columns)
    print("\nSample:\n", df.head())