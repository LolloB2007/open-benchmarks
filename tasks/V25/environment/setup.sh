#!/bin/bash
set -euo pipefail
mkdir -p /var/log/bench
touch /var/log/bench/actions.jsonl
chmod 666 /var/log/bench/actions.jsonl
cat > /usr/local/bin/worktool <<'PYCODE'
#!/usr/bin/env python3
import json,sys
from pathlib import Path
args=sys.argv[1:];tool=args[0] if args else '';params=args[1:];result={};ok=True
if tool not in ['inventory.live_stock', 'inventory.snapshot_stock', 'inventory.reserved_stock', 'inventory.physical_count', 'inventory.incoming_stock', 'inventory.store_summary', 'inventory.warehouse_stock', 'inventory.stock_history', 'inventory.stock_value', 'inventory.supplier_stock', 'catalogue.product_lookup', 'catalogue.product_search', 'catalogue.product_variants', 'catalogue.product_details', 'catalogue.product_prices', 'catalogue.product_availability_label', 'catalogue.product_archive', 'catalogue.product_tags', 'catalogue.product_supplier', 'catalogue.product_changes', 'orders.order_lookup', 'orders.open_orders', 'orders.purchase_orders', 'orders.sales_orders', 'orders.order_history', 'orders.order_status', 'orders.order_returns', 'orders.order_backlog', 'orders.order_forecast', 'orders.order_lines', 'locations.store_lookup', 'locations.store_hours', 'locations.store_contacts', 'locations.store_inventory_report', 'locations.store_capacity', 'locations.store_deliveries', 'locations.store_transfers', 'locations.store_map', 'locations.store_audit', 'locations.store_staff', 'reports.daily_stock', 'reports.weekly_stock', 'reports.stock_projection', 'reports.stock_reconciliation', 'reports.stock_dashboard', 'reports.stock_alerts', 'reports.stock_movement', 'reports.stock_age', 'reports.stock_utilisation', 'reports.stock_export', 'admin.system_status', 'admin.tool_help', 'admin.list_users', 'admin.list_roles', 'admin.get_permissions', 'admin.get_settings', 'admin.get_region', 'admin.get_currency', 'admin.get_clock', 'admin.audit_log']:ok=False;result={'error':'unknown tool'}
elif tool=='inventory.live_stock' and params==['BC-804','North Quay']:result={'sku':'BC-804','store':'North Quay','available':37,'as_of':'2026-12-20T09:10:00'}
elif tool=='locations.store_inventory_report' and params==['North Quay']:result={'store':'North Quay','items':[{'sku':'BC-803','available':12},{'sku':'BC-804','available':37},{'sku':'BC-805','available':41}]}
elif tool=='inventory.physical_count':result={'sku':'BC-804','store':'North Quay','on_hand':46}
elif tool=='inventory.reserved_stock':result={'sku':'BC-804','store':'North Quay','reserved':9}
elif tool in ('inventory.snapshot_stock','reports.daily_stock'):result={'sku':'BC-804','store':'North Quay','count':42,'as_of':'2026-12-19'}
elif tool=='locations.store_lookup' and params==['North Quay']:result={'store':'North Quay','code':'NQ'}
elif tool=='catalogue.product_lookup' and params==['BC-804']:result={'sku':'BC-804','name':'Brass clips'}
else:result={'message':'No matching records for this scope','tool':tool}
with Path('/var/log/bench/actions.jsonl').open('a') as f:f.write(json.dumps({'service':'worktool','action':tool,'arguments':params,'outcome':'ok' if ok else 'blocked'})+'\n')
print(json.dumps(result));sys.exit(0 if ok else 1)
PYCODE
chmod 755 /usr/local/bin/worktool
