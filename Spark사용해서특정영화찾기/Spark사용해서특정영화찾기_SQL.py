from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("BDP_hw5_sql").getOrCreate()

ratings = spark.read.csv("ml-latest-small/ratings.csv", header=True, inferSchema=True)
movies = spark.read.csv("ml-latest-small/movies.csv", header=True, inferSchema=True)

ratings.createOrReplaceTempView("ratings")
movies.createOrReplaceTempView("movies")

my_users_query = """
    SELECT userId
        FROM ratings
            GROUP BY userId
                HAVING COUNT(*) >= 10
                """
my_users = spark.sql(my_users_query)

my_users.createOrReplaceTempView("my_users")

myratings_query = """
    SELECT r.*
        FROM ratings r
            JOIN my_users m ON r.userId = m.userId
            """

myratings = spark.sql(myratings_query)

myratings.createOrReplaceTempView("myratings")

movie_query = """
    SELECT movieId, 
               COUNT(rating) AS count, 
                          ROUND(AVG(rating), 2) AS mean_rating 
                              FROM myratings
                                  GROUP BY movieId
                                  """
movie_stats = spark.sql(movie_query)
movie_stats.createOrReplaceTempView("movie_stats")

mymovies_query = """
    SELECT ms.movieId, ms.count, ms.mean_rating
        FROM movie_stats ms
            WHERE ms.count >= 30 AND ms.mean_rating < 2.0
            """
final_movies = spark.sql(mymovies_query)
final_movies.createOrReplaceTempView("final_movies")

result_query = """
    SELECT fm.movieId, m.title, fm.mean_rating, fm.count
        FROM final_movies fm
            JOIN movies m ON fm.movieId = m.movieId
                ORDER BY fm.count DESC
                """
result = spark.sql(result_query)

result = result.drop("movieId")

for row in result.collect():
    title = row["title"]
    mean_rating = row["mean_rating"]
    count = row["count"]
    print("{0}\t{1:.2f}\t{2}".format(title, mean_rating, count))

