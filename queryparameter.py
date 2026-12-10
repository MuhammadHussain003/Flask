from flask import Flask,request

app = Flask(__name__)

@app.route("/")
def home():
    return "This is our home page"

@app.route("/search")
def search():
    name = request.args.get("name","Guest")
    product = request.args.get("product","unknown product")

    return f"{name} is buying {product}"


if __name__ =="__main__":

    app.run(debug=True)

