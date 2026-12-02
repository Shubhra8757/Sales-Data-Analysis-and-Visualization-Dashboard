SELECT
ROUND(SUM(Sales),2) AS Total_Sales
FROM [Sales Dashboard Cleaned];


SELECT
ROUND(SUM(Profit),2) AS Total_Profit
FROM [Sales Dashboard Cleaned];


SELECT
COUNT(DISTINCT Order_ID) AS Total_Orders
FROM [Sales Dashboard Cleaned];


SELECT
SUM(Quantity) AS Total_Quantity
FROM [Sales Dashboard Cleaned];


SELECT
ROUND(SUM(Sales)/COUNT(DISTINCT Order_ID),2)
AS Average_Order_Value
FROM [Sales Dashboard Cleaned];


SELECT
ROUND(
(SUM(Profit)/SUM(Sales))*100,
2
) AS Profit_Margin
FROM [Sales Dashboard Cleaned];


SELECT
YEAR(Order_Date) AS Year,
MONTH(Order_Date) AS Month,
SUM(Sales) AS Revenue
FROM [Sales Dashboard Cleaned]
GROUP BY
YEAR(Order_Date),
MONTH(Order_Date)
ORDER BY
Year,
Month;


SELECT
YEAR(Order_Date) AS Year,
MONTH(Order_Date) AS Month,
SUM(Profit) AS Profit
FROM [Sales Dashboard Cleaned]
GROUP BY
YEAR(Order_Date),
MONTH(Order_Date)
ORDER BY
Year,
Month;


SELECT
Region,
SUM(Sales) AS Revenue
FROM [Sales Dashboard Cleaned]
GROUP BY Region
ORDER BY Revenue DESC;


SELECT
Region,
SUM(Profit) AS Profit
FROM [Sales Dashboard Cleaned]
GROUP BY Region
ORDER BY Profit DESC;


SELECT
Category,
SUM(Sales) AS Revenue
FROM [Sales Dashboard Cleaned]
GROUP BY Category
ORDER BY Revenue DESC;


SELECT
Category,
SUM(Profit) AS Profit
FROM [Sales Dashboard Cleaned]
GROUP BY Category
ORDER BY Profit DESC;


SELECT
Segment,
SUM(Sales) AS Revenue
FROM [Sales Dashboard Cleaned]
GROUP BY Segment
ORDER BY Revenue DESC;


SELECT
Region,
COUNT(Order_ID) AS Orders
FROM [Sales Dashboard Cleaned]
GROUP BY Region
ORDER BY Orders DESC;


SELECT
MONTH(Order_Date) AS Month,
COUNT(Order_ID) AS Orders
FROM [Sales Dashboard Cleaned]
GROUP BY MONTH(Order_Date)
ORDER BY Month;


SELECT
Region,
Category,
SUM(Sales) AS Revenue
FROM [Sales Dashboard Cleaned]
GROUP BY
Region,
Category
ORDER BY Revenue DESC;



SELECT
Region,
ROUND(
SUM(Sales)*100/
(SUM(SUM(Sales)) OVER()),
2
) AS Sales_Percentage
FROM [Sales Dashboard Cleaned]
GROUP BY Region;


