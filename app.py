from flask import Flask,render_template

app = Flask(__name__)

@app.route("/")

def home():

 storename = "Alpha Solution"
 location = "Banigala"
 product = "Camera"
 price = 120


 return render_template("index.html",
                        storename=storename,
                        location=location,
                        product=product,
                        price = price,
 )

if __name__ == "__main__":

 app.run(debug=True)

