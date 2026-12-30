# Write your MySQL query statement below
SELECT w1.id FROM weather w1 WHERE w1.temperature> 
(SELECT w2.temperature FROM weather w2 WHERE DATEDIFF(w1.recordDate,w2.recordDate)=1);