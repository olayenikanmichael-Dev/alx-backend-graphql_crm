#!/usr/bin/env python3

from gql import gql, Client
from gql.transport.requests import RequestsHTTPTransport
from datetime import datetime, timedelta

# GraphQL endpoint
GRAPHQL_URL = "http://localhost:8000/graphql"

# Setup transport and client
transport = RequestsHTTPTransport(
    url=GRAPHQL_URL,
    verify=True,
    retries=3,
)

client = Client(transport=transport, fetch_schema_from_transport=True)

# Calculate date range (last 7 days)
seven_days_ago = (datetime.now() - timedelta(days=7)).isoformat()

# GraphQL query
query = gql(
    """
    query GetRecentOrders($date: DateTime!) {
      orders(orderDate_Gte: $date, status: "PENDING") {
        id
        customer {
          email
        }
      }
    }
    """
)

# Execute query
result = client.execute(query, variable_values={"date": seven_days_ago})

# Log results
log_file = "/tmp/order_reminders_log.txt"
timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

with open(log_file, "a") as f:
    for order in result.get("orders", []):
        f.write(
            f"[{timestamp}] Order ID: {order['id']}, "
            f"Customer Email: {order['customer']['email']}\n"
        )

print("Order reminders processed!")
