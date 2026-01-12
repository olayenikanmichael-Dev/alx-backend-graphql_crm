#!/bin/bash

# Absolute path to project root (adjust if needed)
PROJECT_DIR="$(cd "$(dirname "$0")/../.." && pwd)"

TIMESTAMP=$(date "+%Y-%m-%d %H:%M:%S")

DELETED_COUNT=$(python3 "$PROJECT_DIR/manage.py" shell << EOF
from django.utils import timezone
from datetime import timedelta
from crm.models import Customer

one_year_ago = timezone.now() - timedelta(days=365)
qs = Customer.objects.filter(orders__isnull=True, created_at__lt=one_year_ago)
count = qs.count()
qs.delete()
print(count)
EOF
)

echo "[$TIMESTAMP] Deleted customers: $DELETED_COUNT" >> /tmp/customer_cleanup_log.txt
