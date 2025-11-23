from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///events.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class Event(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    location = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    date_time = db.Column(db.DateTime, nullable=False)
    rsvp_count = db.Column(db.Integer, default=0)

@app.route('/')
def home():
    events = Event.query.order_by(Event.date_time).all()
    return render_template('home.html', events=events)

@app.route('/ra-dashboard', methods=['GET', 'POST'])
def dashboard():
    if request.method == 'POST':
        title = request.form['title']
        loc = request.form['location']
        desc = request.form['description']
        dt_obj = datetime.strptime(request.form['date_time'], '%Y-%m-%dT%H:%M')
        
        new_event = Event(title=title, location=loc, description=desc, date_time=dt_obj)
        db.session.add(new_event)
        db.session.commit()
        return redirect(url_for('home'))
    return render_template('dashboard.html')

@app.route('/rsvp/<int:event_id>')
def rsvp(event_id):
    event = Event.query.get_or_404(event_id)
    event.rsvp_count += 1
    db.session.commit()
    return redirect(url_for('home'))

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
    