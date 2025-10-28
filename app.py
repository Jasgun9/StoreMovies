
from flask import Flask, render_template, request, jsonify
from bson import json_util, ObjectId
import json
import uuid
# from flask_sqlalchemy import SQLAlchemy
from flask_pymongo import PyMongo
from imdb import Cinemagoer
app = Flask(__name__)
# app.config['SQLALCHEMY_DATABASE_URI'] = "mysql://sql12755492:HxDxvI95iQ@sql12.freesqldatabase.com/sql12755492"
# db = SQLAlchemy(app)
app.config["MONGO_URI"] = "mongodb+srv://aashujasgun:hSQEeiBlsHNSgAgM@maincluster.z0b2m.mongodb.net/Database?retryWrites=true&w=majority&appName=MainCluster"
mongo = PyMongo(app)

ia = Cinemagoer()

# class Movie(db.Model):
#     sno = db.Column(db.Integer, primary_key=True)
#     Name = db.Column(db.String(100), nullable=False)
#     date = db.Column(db.Date, nullable=False)
#     mode = db.Column(db.String(30), nullable=False)
#     ntime = db.Column(db.Integer, nullable=False)
#     language = db.Column(db.String(30), nullable=False)
#     special = db.Column(db.String(200))



@app.route("/getData")
def getData():
    movies = [i for i in mongo.db.movies.find()]
    movies = [json.loads(json_util.dumps(i)) for i in movies]
    return movies






@app.route('/search', methods=["GET"])
def search():
    
    if request.method=="GET":

        movieName = request.args.get('movieName', '')
        if not movieName:
            return jsonify([])

    # Search for movies using IMDbPY
        obj = ia.search_movie(movieName)
        # data = {}
        # j = 0
        # for i in obj:
        #     data[j] = [i.get("title"),i.getID(), i.get("full-size cover url")]
        #     j = j +1
        data = []
        for i in obj:
            data.append(i.get("title"))
    # Extract movie titles from the results
        return jsonify(data)



@app.route("/editData", methods=["GET"])
def editData():
    
    name = request.args.get("name")
    date = request.args.get("date")
    typee = request.args.get("type")
    season = request.args.get("season")
    mode = request.args.get("mode")
    language = request.args.get("language")
    spl = request.args.get("spl")
    editingid = request.args.get("editingid")


    
    if(date == ""):
        date = "Not Known"

    content = {
        "name":name,
        "date":date,
        "type":typee,
        "season":season,
        "mode":mode,
        "language":language,
        "spl":spl,
    }

    mongo.db.movies.update_one({"sno":editingid}, {"$set":content})

    return jsonify(message="success")


@app.route("/addMovie", methods=["GET"])
def addMovie():

    # data = [i for i in mongo.db.movies.find()]
    sno = str(uuid.uuid4())

    name = request.args.get("name")
    date = request.args.get("date")
    typee = request.args.get("type")
    season = request.args.get("season")
    mode = request.args.get("mode")
    ntimedata = len([i for i in mongo.db.movies.find({"name":name, "season":season})]) + 1
    ntime = ntimedata
    language = request.args.get("language")
    spl = request.args.get("spl")
    imageurl = ia.search_movie(name)[0].get("full-size cover url")
    # imageurl = None

    if(date == ""):
        date = "Not Known"


    # mongo.db.movies.insert_one({"name":"aashu"})
    print(sno,name, date, typee, season, mode, ntime, language, spl, imageurl)

    content = {
        "sno":sno,
        "name":name,
        "date":date,
        "type":typee,
        "season":season,
        "mode":mode,
        "ntime":ntime,
        "language":language,
        "spl":spl,
        "imageurl":imageurl
    }
    mongo.db.movies.insert_one(content)
    return jsonify(message="success")


@app.route("/getCode", methods=["GET"])
def getCode():
    if request.method=="GET":
        name = request.args.get('name', '')
        obj = ia.search_movie(name)[0]
        
    return obj.getID()



@app.route('/')
def home():
    # moviee = Movie.query.filter_by().all()
    # mongo.db.movies.insert_one({"name":"aashu"})
    movies = [i for i in mongo.db.movies.find()]
    movies = [json.loads(json_util.dumps(i)) for i in movies]
    # print(movies)
    return render_template("index.html", movies= movies)



@app.route("/test")
def test():
    
    return render_template('test.html')


# @app.route('/show<string:movie_slug>', methods=["GET"])
# def show(movie_slug):
#     moviee = Movie.query.filter_by(slug=movie_slug).first()
#     return render_template("index.html")



# @app.route('/edit<string:sno>', methods=["GET"])
# def show(sno):
#     moviee = Movie.query.filter_by(slug=movie_slug).first()
#     return render_template("index.html")





# @app.route('/addmovie', methods=["GET", "POST"])
# def addmovie():
#     if request.method=="POST":
#         db.session.add()
#         db.session.commit()
        


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
