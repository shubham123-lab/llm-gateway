SELECT app_name,
       COUNT(*)               AS total_requests,
       SUM(from_cache)        AS cache_hits,
       ROUND(SUM(cost), 6)    AS total_cost
FROM request_logs
GROUP BY app_name;