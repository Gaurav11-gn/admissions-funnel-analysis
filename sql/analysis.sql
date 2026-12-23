-- 1. Overall conversion
SELECT COUNT(*) AS enquiries, SUM(joined) AS admissions, ROUND(100.0*SUM(joined)/COUNT(*),1) AS conversion_pct
FROM enquiries;

-- 2. Which sources bring admissions, not just enquiries?
SELECT source, COUNT(*) AS enquiries, SUM(joined) AS admissions,
       ROUND(100.0*SUM(joined)/COUNT(*),1) AS conversion_pct, ROUND(AVG(response_hours),1) AS avg_response_hours
FROM enquiries GROUP BY source ORDER BY conversion_pct DESC;

-- 3. Does slow follow-up go with fewer admissions?
SELECT response_band, COUNT(*) AS enquiries, ROUND(100.0*SUM(joined)/COUNT(*),1) AS conversion_pct
FROM enquiries GROUP BY response_band ORDER BY response_band;

-- 4. Is that still true inside each source? (fair comparison)
SELECT source, CASE WHEN response_hours <= 6 THEN 'Within 6h' ELSE 'Later or never' END AS speed,
       COUNT(*) AS enquiries, ROUND(100.0*SUM(joined)/COUNT(*),1) AS conversion_pct
FROM enquiries GROUP BY source, speed ORDER BY source, speed DESC;

-- 5. Fee value by course (JOIN + window function)
WITH c AS (
  SELECT co.course_name, COUNT(*) AS enquiries, SUM(e.joined) AS admissions, SUM(e.joined*co.fee_inr) AS fee_value_inr
  FROM enquiries e JOIN courses co ON co.course_id = e.course_id GROUP BY co.course_name)
SELECT *, RANK() OVER (ORDER BY fee_value_inr DESC) AS value_rank FROM c ORDER BY value_rank;
