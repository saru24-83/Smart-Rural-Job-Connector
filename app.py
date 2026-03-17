from flask import Flask, render_template, request
import speech_recognition as sr

app = Flask(__name__)from flask import Flask, render_template, request
import speech_recognition as sr

app = Flask(__name__)

app.config["TEMPLATES_AUTO_RELOAD"] = True

jobs = []
community_posts = []
ratings = []

users = 0
jobs_posted = 0
people_hired = 0
working_people = 0


app.config["TEMPLATES_AUTO_RELOAD"] = True

jobs = []
community_posts = []
ratings = []

users = 0
jobs_posted = 0
people_hired = 0
working_people = 0


@app.route("/")
def home():
    return render_template("index.html")


# JOB POSTING
@app.route("/jobs", methods=["GET", "POST"])
def jobs_page():
    global jobs_posted

    if request.method == "POST":
        job = {
            "title": request.form["title"],
            "location": request.form["location"],
            "skill": request.form["skill"],
            "contact": request.form["contact"]
        }

        jobs.append(job)
        jobs_posted += 1

    return render_template("jobs.html", jobs=jobs)


# COMMUNITY REQUEST
@app.route("/community", methods=["GET", "POST"])
def community():

    if request.method == "POST":

        post = {
            "request": request.form["request"],
            "contact": request.form["contact"]
        }

        community_posts.append(post)

    return render_template("community.html", posts=community_posts)


# SKILL BASED SEARCH
@app.route("/skill_match", methods=["POST"])
def skill_match():

    user_skill = request.form["skill"]

    matched = []

    for job in jobs:
        if user_skill.lower() in job["skill"].lower():
            matched.append(job)

    return render_template("jobs.html", jobs=matched)


# SKILL TRAINING PAGE
@app.route("/training")
def training():
    return render_template("training.html")


# GOVERNMENT SCHEMES
@app.route("/schemes")
def schemes():
    return render_template("schemes.html")


# IMPACT DASHBOARD
@app.route("/dashboard")
def dashboard():
    return render_template(
        "dashboard.html",
        users=users,
        jobs_posted=jobs_posted,
        hired=people_hired,
        working=working_people
    )


# VOICE JOB SEARCH
@app.route("/voice_search")
def voice_search():

    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("Speak your skill")
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio)
        print("You said:", text)

        matched_jobs = []

        for job in jobs:
            if text.lower() in job["skill"].lower():
                matched_jobs.append(job)

        return render_template("jobs.html", jobs=matched_jobs)

    except:
        return "Voice not recognized"


# WORKER RATING
@app.route("/rate_worker", methods=["POST"])
def rate_worker():

    rating = {
        "worker": request.form["worker"],
        "rating": request.form["rating"]
    }

    ratings.append(rating)

    return "Rating submitted"


# VILLAGE SKILL MAP
@app.route("/skill_map")
def skill_map():

    village_data = {

        "Village A": {
            "electricians": 10,
            "plumbers": 5,
            "farm_workers": 20
        },

        "Village B": {
            "carpenters": 6,
            "tractor_drivers": 8
        }

    }

    return render_template("map.html", data=village_data)


# AI JOB RECOMMENDATION
@app.route("/ai_recommend", methods=["POST"])
def ai_recommend():

    user_skill = request.form["skill"]

    recommended_jobs = []

    for job in jobs:

        if user_skill.lower() in job["skill"].lower():
            recommended_jobs.append(job)

    if len(recommended_jobs) == 0:
        message = "No direct job match found. Try learning a related skill."
    else:
        message = "AI Recommended Jobs Based on Your Skill"

    return render_template("jobs.html", jobs=recommended_jobs, message=message)


if __name__ == "__main__":
    app.run(debug=True)