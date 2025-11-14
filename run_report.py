import sqlite3

conn = sqlite3.connect("ecommerce.db")
cur = conn.cursor()

query = """
SELECT
  u.name AS user_name,
  o.id AS order_id,
  o.order_date,
  p.name AS product_name,
  oi.quantity,
  oi.item_price,
  oi.quantity * oi.item_price AS line_total
FROM orders o
JOIN users u ON o.user_id = u.id
JOIN order_items oi ON oi.order_id = o.id
JOIN products p ON oi.product_id = p.id
ORDER BY o.order_date;
"""

rows = cur.execute(query).fetchall()

# Print header
print("user_name | order_id | order_date | product_name | quantity | item_price | line_total")
print("-" * 80)

# Print rows
for row in rows:
    print(" | ".join(str(x) for x in row))

conn.close()
