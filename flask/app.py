# app.py - Medina Dog Grooming
from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return "Hello from Medina Dog Grooming!"

# NEW: a second route. Visiting /about runs the about() function.
@app.route("/about")
def about():
    return "We have been washing dogs in Medina since 2010."

def main():
    app.run(debug=True)

if __name__ == "__main__":
    main()