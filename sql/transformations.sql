-- Monthly crime trend
SELECT
  substr([DATE OCC],
    INSTR([DATE OCC], '/') + INSTR(substr([DATE OCC], INSTR([DATE OCC], '/') + 1), '/') + 1,
    4) || '-' ||
  printf('%02d', CAST(substr([DATE OCC], 1, INSTR([DATE OCC], '/') - 1) AS INTEGER)) as month,
  COUNT(*) as total_crimes
FROM crime_data
GROUP BY month
ORDER BY month;

-- Clearance rate by area
SELECT [AREA NAME],
       COUNT(*) as total_crimes,
       ROUND(100.0 * SUM(CASE WHEN [Status Desc] != 'Invest Cont' THEN 1 ELSE 0 END) / COUNT(*), 1) as clearance_pct
FROM crime_data
GROUP BY [AREA NAME]
ORDER BY clearance_pct ASC;

-- Top crime types
SELECT [Crm Cd Desc],
       COUNT(*) as total
FROM crime_data
GROUP BY [Crm Cd Desc]
ORDER BY total DESC
LIMIT 15;
