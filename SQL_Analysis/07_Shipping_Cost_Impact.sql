SELECT
    Transport_Mode,
    COUNT(*) AS Total_Deliveries,
    ROUND(SUM(Freight_Cost_INR), 2) AS Total_Freight_Cost,
    ROUND(SUM(Distance_KM), 2) AS Total_Distance_KM,
    ROUND(
        SUM(Freight_Cost_INR) / NULLIF(SUM(Distance_KM), 0),
        2
    ) AS Freight_Cost_Per_KM
FROM Logistics_Shipments
WHERE Shipment_Status = 'Delivered'
  AND Actual_Delivery_Date IS NOT NULL
GROUP BY Transport_Mode
ORDER BY Total_Freight_Cost DESC;