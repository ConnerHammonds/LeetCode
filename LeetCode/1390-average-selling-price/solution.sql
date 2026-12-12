# Write your MySQL query statement below

SELECT p.product_id, COALESCE(ROUND(SUM(u.units * p.price) / SUM(units), 2), 0) as average_price
FROM Prices p
LEFT JOIN UnitsSold u on p.product_id = u.product_id
and u.purchase_date BETWEEN p.start_date and p.end_date
GROUP BY p.product_id
ORDER BY p.product_id
