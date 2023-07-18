--write a SQL query to list the titles and release years of all Harry Potter movies, in chronological order
 WHERE id IN(
     SELECT movie_id FROM stars
     WHERE person_id IN(
         SELECT id FROM people
         WHERE name IS 'Daniel Radcliffe'
     )
 );