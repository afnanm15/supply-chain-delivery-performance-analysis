WITH Delivery_KPIs AS (
    SELECT
        p.PO_Line_ID,
        CAST(
            julianday(l.Actual_Delivery_Date) -
            julianday(p.Promised_Date)
            AS INTEGER
        ) AS Delay_Days,
        l.Freight_Cost_INR,
        l.Distance_KM
    FROM Procurement p
    JOIN Logistics_Shipments l
        ON p.PO_Line_ID = l.PO_Line_ID
    WHERE l.Shipment_Status = 'Delivered'
      AND l.Actual_Delivery_Date IS NOT NULL
)
SELECT
    COUNT(*) AS Total_Delivered,

    SUM(CASE WHEN Delay_Days <= 0 THEN 1 ELSE 0 END)
        AS On_Time_Deliveries,

    SUM(CASE WHEN Delay_Days > 0 THEN 1 ELSE 0 END)
        AS Late_Deliveries,

    ROUND(
        100.0 * SUM(CASE WHEN Delay_Days <= 0 THEN 1 ELSE 0 END)
        / COUNT(*), 2
    ) AS On_Time_Delivery_Rate,

    ROUND(AVG(Delay_Days), 2)
        AS Average_Signed_Delivery_Difference,

    ROUND(
        AVG(CASE WHEN Delay_Days > 0 THEN Delay_Days END), 2
    ) AS Average_Late_Delivery_Days,

    ROUND(SUM(Freight_Cost_INR), 2)
        AS Total_Freight_Cost,

    ROUND(AVG(Freight_Cost_INR), 2)
        AS Average_Freight_Cost,

    ROUND(
        SUM(Freight_Cost_INR) / NULLIF(SUM(Distance_KM), 0), 2
    ) AS Freight_Cost_Per_KM

FROM Delivery_KPIs;