from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///campusops.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Database Model
class Complaint(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    email = db.Column(db.String(100))
    category = db.Column(db.String(100))
    issue = db.Column(db.Text)
    status = db.Column(db.String(20), default="Pending")

# Create Database
with app.app_context():
    db.create_all()

# Home Page
@app.route("/")
def home():
    return render_template("complaint.html")

# Submit Complaint
@app.route("/submit", methods=["POST"])
def submit():

    complaint = Complaint(
        name=request.form["name"],
        email=request.form["email"],
        category=request.form["category"],
        issue=request.form["issue"]
    )

    db.session.add(complaint)
    db.session.commit()

    return redirect("/admin")

# Admin Dashboard
@app.route("/admin")
def admin():

    complaints = Complaint.query.all()

    total = Complaint.query.count()

    pending = Complaint.query.filter_by(
        status="Pending"
    ).count()

    resolved = Complaint.query.filter_by(
        status="Resolved"
    ).count()

    return render_template(
        "admin.html",
        complaints=complaints,
        total=total,
        pending=pending,
        resolved=resolved
    )

# Resolve Complaint
@app.route("/resolve/<int:id>")
def resolve(id):

    complaint = Complaint.query.get(id)

    if complaint:
        complaint.status = "Resolved"
        db.session.commit()

    return redirect("/admin")

if __name__ == "__main__":
    app.run(debug=True)