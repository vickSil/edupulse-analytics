-- Execute no banco outputs/education.sqlite
SELECT s.track, COUNT(*) AS atividades,
       ROUND(AVG(a.score),2) AS nota_media,
       ROUND(100*AVG(a.submitted),2) AS entregas_pct
FROM students s JOIN activity a USING(student_id)
GROUP BY s.track;
-- Acompanhar a evolução semanal das entregas
SELECT week, ROUND(100*AVG(submitted),2) AS entregas_pct
FROM activity GROUP BY week ORDER BY week;
