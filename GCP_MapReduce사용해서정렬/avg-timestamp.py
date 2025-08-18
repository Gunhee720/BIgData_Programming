from mrjob.job import MRJob
from mrjob.step import MRStep
from datetime import datetime
from statistics import mean

class AverageRatingByYear(MRJob):
    def steps(self):
        return[
            MRStep(mapper=self.mapper_get_year_rating,
            reducer=self.reducer_mean_ratings)
            ]

    def mapper_get_year_rating(self, _, line):
        user_id, movie_id, rating, timestamp = line.split(',')
        if user_id != 'userId':
            year = datetime.utcfromtimestamp(int(timestamp)).year
            yield year, float(rating)

    def reducer_mean_ratings(self, year, ratings):
        yield year, mean(ratings)


if __name__ == '__main__':
    AverageRatingByYear.run()
