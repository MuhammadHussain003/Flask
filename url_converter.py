from flask import Flask
from uuid import UUID


app = Flask(__name__)

@app.route("/")
def home():
    return "welcome to home page"


#interger url converter
@app.route("/userid/<int:id>")
def user(id):
    return f"Hello userid{id}"

#String url converter
@app.route("/employee/<string:name>")
def employee(name):
    return f"Hello Mr {name}"

#float url converter
@app.route("/buy/<float:price>")
def buy(price):
    return f"This Product may cost {price}Rupees"

#Path url converter
@app.route("/files/<path:folder_path>")
def files(folder_path):
    return folder_path

@app.route("/product/<uuid:product_id>")
def product(product_id):
    return str(product_id)

if __name__ == "__main__":
    app.run(debug=True)