# Write your MySQL query statement below
SELECT s.user_id, COALESCE(ROUND(SUM(CASE
                        when c.action = "confirmed" then 1
                        else 0 END) / COUNT(c.action), 2), 0) as confirmation_rate
FROM Signups s
LEFT JOIN Confirmations c on s.user_id = c.user_id
GROUP BY s.user_id
ORDER BY confirmation_rate
