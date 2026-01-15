from flask import Flask
from flask import render_template

app = Flask(__name__)

@app.route("/page/<name1>") #route 接收 FastAPI 裡的 GET 這個方法
def home(name1):
    return render_template("index.html", name=name1)

if __name__ == "__main__":
    app.run(debug=True)