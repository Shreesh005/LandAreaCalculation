from flask import Flask, request, render_template

app = Flask(__name__)

def triangle_area(a, b, c):
    if a + b <= c or b + c <= a or c + a <= b:
        return None
    s = (a + b + c) / 2
    return (s * (s - a) * (s - b) * (s - c)) ** 0.5

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/calculate', methods=['POST'])
def calculate():
    try:
        AB = float(request.form['AB'])
        AD = float(request.form['AD'])
        BD = float(request.form['BD'])
        BC = float(request.form['BC'])
        CD = float(request.form['CD'])
    except:
        return render_template("index.html", message="❌ Please enter valid numbers")

    area1 = triangle_area(AB, AD, BD)
    area2 = triangle_area(BC, CD, BD)

    if area1 is None or area2 is None:
        return render_template("index.html", message="❌ Invalid measurements")

    total = area1 + area2

    return render_template(
    "index.html",
    message=f"✅ Total Area: {total:.2f} square units",
    AB=AB,
    AD=AD,
    BD=BD,
    BC=BC,
    CD=CD
)

if __name__ == "__main__":
    app.run(debug=True)
