from imdb import Cinemagoer

ia = Cinemagoer()

# m = ia.search_movie('Mirzapur')
# print(m[0].get('full-size cover url'))
# print(m)

# for i in dir(ia):
#     print(i)



test_movies = {}
for i in range(1100000, 1100015):
    test_movies[f'movie_{i}'] = ia.get_movie(f'{i}')
    print(i)
print(test_movies)