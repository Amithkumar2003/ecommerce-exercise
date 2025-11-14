.headers on
.mode columns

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
