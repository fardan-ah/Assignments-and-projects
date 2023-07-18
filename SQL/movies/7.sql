--write a SQL query to list all movies released in 2010 and their ratings, in descending order by rating. For movies with the same rating, order them alphabetically by title.
SELECT title, ratings.rating FROM movies
WHERE year IS 2010
--JOIN ratings ON movies.year = ratings.rating
