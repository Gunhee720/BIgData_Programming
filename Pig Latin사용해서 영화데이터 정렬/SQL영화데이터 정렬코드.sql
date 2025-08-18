
WITH RECURSIVE genre_split AS (
    -- 초기 단계: 첫 번째 장르를 추출하고 나머지 장르를 설정
    SELECT
        m.movieId,
        SUBSTRING_INDEX(m.genres, '|', 1) AS genre,
        r.rating,
        CASE
            WHEN m.genres LIKE '%|%' THEN
                SUBSTRING(m.genres, LOCATE('|', m.genres) + 1)
            ELSE
                NULL
            END AS remaining_genres
    FROM
        movies m
            JOIN
        (SELECT *
         FROM ratings
         WHERE movieId IN (
             SELECT movieId
             FROM ratings
             GROUP BY movieId
             HAVING COUNT(*) >= 30
         )) r ON m.movieId = r.movieId

    UNION ALL

    -- 재귀 단계: 나머지 장르를 처리
    SELECT
        movieId,
        CASE
            WHEN remaining_genres LIKE '%|%' THEN
                SUBSTRING_INDEX(remaining_genres, '|', 1)
            ELSE
                remaining_genres -- 장르가 하나 남았을 경우 그대로 가져오기
            END AS genre,
        rating,
        CASE
            WHEN remaining_genres LIKE '%|%' THEN
                SUBSTRING(remaining_genres, LOCATE('|', remaining_genres) + 1)
            ELSE
                NULL
            END AS remaining_genres
    FROM
        genre_split
    WHERE
        remaining_genres IS NOT NULL -- remaining_genres가 NULL일 경우 재귀하지 않음
)
SELECT
    genre,
    COUNT(*) AS count,
    AVG(rating) AS average_rating
FROM
    genre_split
GROUP BY
    genre
ORDER BY
    count DESC;

#--------------------------------------------------------------------------------




