from flask import Flask, render_template
from KnightTour import get_knight_tour

app = Flask(__name__)

@app.route("/")
def index():
    board, steps, indices = get_knight_tour()
    return render_template("index.html", board=board, steps=steps, indices=indices)

if __name__ == "__main__":
    app.run(debug=True)