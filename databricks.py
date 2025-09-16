import requests

class Databricks:
    def __init__(self, d_key, warehouse_key, query_statement):
        self.d_key = d_key
        self.warehouse_key = warehouse_key
        self.statement = query_statement

    def headers(self):
        return {
            "Authorization": f"Bearer {self.d_key}",
            "Content-Type": "application/json"
        }

    def execute_query(self):
        url = "https://dbc-57636c04-1ad5.cloud.databricks.com/api/2.0/sql/statements"

        payload = {
            "statement": self.statement,
            "warehouse_id": self.warehouse_key
        }

        try:
            response = requests.post(url, headers=self.headers(), json=payload, timeout=30)

            if response.status_code == 200:
                return response.json()
            else:
                print(f"{response.status_code} --> {response.content}")
                return None

        except requests.exceptions.RequestException as e:
            print(f"Request failed: {e}")
            return None