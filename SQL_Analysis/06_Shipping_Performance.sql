SELECT
    l.Transport_Mode,
    COUNT(*) AS Total_Deliveries,
    SUM(
        CASE
            WHEN julianday(l.Actual_Delivery_Date) >
                 julianday(p.Promised_Date)
            THEN 1 ELSE 0
        END
    ) AS Late_Deliveries,
    ROUND(
        100.0 * SUM(
            CASE
                WHEN julianday(l.Actual_Delivery_Date) >
                     julianday(p.Promised_Date)
                THEN 1 ELSE 0
            END
        ) / COUNT(*), 2
    ) AS Late_Delivery_Rate,
    ROUND(AVG(l.Freight_Cost_INR), 2) AS Average_Freight_Cost
FROM Procurement AS p
JOIN Logistics_Shipments AS l
    ON p.PO_Line_ID = l.PO_Line_ID
WHERE l.Shipment_Status = 'Delivered'
  AND l.Actual_Delivery_Date IS NOT NULL
GROUP BY l.Transport_Mode
ORDER BY Late_Delivery_Rate DESC;