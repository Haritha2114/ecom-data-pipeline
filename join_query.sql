SELECT 
    c.name AS customer_name,
    c.city,
    o.order_id,
    o.order_date,
    p.product_name,
    oi.quantity,
    oi.subtotal,
    pay.payment_method,
    pay.amount
FROM 
    orders o
    INNER JOIN customers c ON o.customer_id = c.customer_id
    INNER JOIN order_items oi ON o.order_id = oi.order_id
    INNER JOIN products p ON oi.product_id = p.product_id
    INNER JOIN payments pay ON o.order_id = pay.order_id
ORDER BY 
    o.order_date DESC;