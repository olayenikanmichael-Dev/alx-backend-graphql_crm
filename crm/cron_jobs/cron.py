from datetime import datetime
import requests

LOG_FILE = "/tmp/low_stock_updates_log.txt"
GRAPHQL_ENDPOINT = "http://localhost:8000/graphql"

def update_low_stock():
    timestamp = datetime.now().strftime("%d/%m/%Y-%H:%M:%S")

    mutation = """
    mutation {
      updateLowStockProducts {
        products {
          name
          stock
        }
        message
      }
    }
    """

    try:
        response = requests.post(
            GRAPHQL_ENDPOINT,
            json={"query": mutation},
            timeout=10
        )
        response.raise_for_status()
        data = response.json().get("data", {}).get("updateLowStockProducts", {})
        updated_products = data.get("products", [])

        with open(LOG_FILE, "a") as f:
            if updated_products:
                for product in updated_products:
                    f.write(f"[{timestamp}] Updated {product['name']}: Stock = {product['stock']}\n")
            f.write(f"[{timestamp}] {data.get('message', 'No products updated')}\n")

    except Exception as e:
        with open(LOG_FILE, "a") as f:
            f.write(f"[{timestamp}] ERROR: {str(e)}\n")
