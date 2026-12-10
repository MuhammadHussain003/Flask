from flask import Flask,render_template

app = Flask(__name__)

@app.route("/")

def home():

 name = "Hussain"
 fname = "Abbas"
 age = "23"

 return render_template("index.html",
                        name=name,
                        fname=fname,
                        age=age)

if __name__ == "__main__":

 app.run(debug=True)

