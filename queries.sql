-- Q1: Top Inventors
SELECT name, COUNT(patent_id) as patent_count
FROM inventors
GROUP BY name
ORDER BY patent_count DESC
LIMIT 10;

-- Q2: Top Companies
SELECT company_name, COUNT(patent_id) as patent_count
FROM companies
GROUP BY company_name
ORDER BY patent_count DESC
LIMIT 10;

-- Q3: Countries
SELECT country, COUNT(patent_id) as total_patents
FROM inventors
GROUP BY country
ORDER BY total_patents DESC;

-- Q4: Trends Over Time
SELECT year, COUNT(patent_id) as yearly_total
FROM patents
GROUP BY year
ORDER BY year ASC;

-- Q5: JOIN Query (Combining Patents, Inventors, and Companies)
SELECT p.title, i.name as inventor, c.company_name
FROM patents p
JOIN inventors i ON p.patent_id = i.patent_id
JOIN companies c ON p.patent_id = c.patent_id
LIMIT 10;

-- Q6: CTE Query (Using WITH statement)
WITH CompanyCounts AS (
    SELECT company_name, COUNT(patent_id) as count
    FROM companies
    GROUP BY company_name
)
SELECT * FROM CompanyCounts WHERE count > 5;

-- Q7: Ranking Query (Window Function)
SELECT name, 
       COUNT(patent_id) as patent_count,
       RANK() OVER (ORDER BY COUNT(patent_id) DESC) as inventor_rank
FROM inventors
GROUP BY name
LIMIT 10;