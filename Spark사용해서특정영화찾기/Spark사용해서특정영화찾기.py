from pyspark import SparkConf, SparkContext
from itertools import islice
import csv
import re
def parse_rating(line):
    fields = line.split(",")
    return (int(fields[0]), int(fields[1]), float(fields[2]))

def parse_movie(line):
    fields = line.split(",")
    return (int(fields[0]), fields[1])

if __name__ == "__main__":
    conf = SparkConf().setAppName("BDP_HW5_RDD")
    sc = SparkContext(conf=conf)


    rating_lines = sc.textFile("hdfs:///user/maria_dev/ml-latest-small/ratings.csv")
    movie_lines = sc.textFile("hdfs:///user/maria_dev/ml-latest-small/movies.csv")

    ratings = rating_lines.mapPartitionsWithIndex(
        lambda idx, it: islice(it, 1, None) if idx == 0 else it
    ).map(parse_rating)

    movies = movie_lines.mapPartitionsWithIndex(
        lambda idx, it: islice(it, 1, None) if idx == 0 else it
    ).map(parse_movie)

    user_counts = ratings.map(lambda x: (x[0], 1)).reduceByKey(lambda x, y: x + y)

    valid_users = user_counts.filter(lambda x: x[1] >= 10)
    valid_user_ids = valid_users.map(lambda x: (x[0], None))

    filtered_ratings = ratings.map(lambda x: (x[0], x)) \
                              .join(valid_user_ids) \
                              .map(lambda x: x[1][0])

                              

    movie_stats = filtered_ratings.map(lambda x: (x[1], (x[2], 1))) \
                                  .reduceByKey(lambda x1, x2: (x1[0] + x2[0], x1[1] + x2[1])) \
                                  .map(lambda x: (x[0], x[1][1], round(x[1][0] / x[1][1], 2)))

    filtered_movies = movie_stats.filter(lambda x: x[1] >= 30 and x[2] < 2.0)

    movies_with_title = filtered_movies.map(lambda x: (x[0], x)) \
                                       .join(movies) \
                                       .map(lambda x: (x[1][1], x[1][0][2], x[1][0][1]))

    sorted_movies = movies_with_title.sortBy(lambda x: x[2], ascending=False)

    for row in movies_with_title.collect():
        print("{0}\t{1:.2f}\t{2}".format(row[0], row[1], row[2]))

