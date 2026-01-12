from celery import shared_task
import requests
from datetime import datetime

GRAPHQL_ENDPOINT = "http://localhost:8000/graphql"
LOG_FILE = "/tmp/crm_report_log.txt"

@shared_task
def generate_crm_report():
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    query = """
    query {
      totalCustomers: customersCount
      totalOrders: ordersCount
      totalRevenue: totalRevenue
    }
    """

    try:
        response = requests.post(GRAPHQL_ENDPOINT, json={"query": query}, timeout=10)
        response.raise_for_status()
        data = response.json().get("data", {})

        customers = data.get("totalCustomers", 0)
        orders = data.get("totalOrders", 0)
        revenue = data.get("totalRevenue", 0)

        with open(LOG_FILE, "a") as f:
            f.write(f"{timestamp} - Report: {customers} customers, {orders} orders, {revenue} revenue\n")

    except Exception as e:
        with open(LOG_FILE, "a") as f:
            f.write(f"{timestamp} - ERROR generating report: {str(e)}\n")
