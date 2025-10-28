from imdb import Cinemagoer

ia = Cinemagoer()



print(ia.search_movie("Mirzapur")[0].get("cover url"))
