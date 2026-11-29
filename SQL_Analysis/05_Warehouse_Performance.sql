SELECT
    w.Warehouse_ID,
    w.Warehouse_Name,
    w.City,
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
    ) AS Late_Delivery_Rate
FROM Procurement AS p
JOIN Logistics_Shipments AS l
    ON p.PO_Line_ID = l.PO_Line_ID
JOIN Warehouse_Master AS w
    ON l.Destination_Warehouse_ID = w.Warehouse_ID
WHERE l.Shipment_Status = 'Delivered'
  AND l.Actual_Delivery_Date IS NOT NULL
GROUP BY w.Warehouse_ID, w.Warehouse_Name, w.City
ORDER BY Late_Delivery_Rate DESC;