# flask is a micro web framework for Python
# it is used to create web applications easily

from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
# SQLAlchemy is an ORM (Object Relational Mapper) for Python

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///todo.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
# the above line configures the database URI and disables track modifications
db = SQLAlchemy(app)

class Todo(db.Model):
    sno = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    desc = db.Column(db.String(500), nullable=False)
    date_created = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self) -> str:
        return f"{self.sno} - {self.title}"
    
@app.route('/')
def hello_world():
    return render_template('index.html')
# the above function will render the index.html file when the root URL is accessed
    # return 'Hello, World!'

@app.route("/pages")
def pages():
    return "This is the pages route."

if __name__ == "__main__":
    app.run(debug=True, port=8000)
# the app will run in debug mode, which is useful for development