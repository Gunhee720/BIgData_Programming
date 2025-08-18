from mrjob.job import MRJob
from mrjob.step import MRStep
from statistics import mean

class popmovie(MRJob):
    def steps(self):
        return[
            MRStep(mapper=self.map_rating_count,
                   reducer=self.reduce_rating_count),
            MRStep(reducer=self.reduce_sort)
             ]
    def map_rating_count(self,_,line):
        userid, movieid, rating, timestamp = line.split(',')
        if userid !='userId':
            yield (movieid,float(rating))
        

    def reduce_rating_count(self, movie_id,ratings):
        yield(10-mean(ratings), movie_id)

    def reduce_sort(self, avg, movie_ids):
        for movie in movie_ids:
            yield(movie,10-avg)

if __name__ =='__main__':
    popmovie.run()
