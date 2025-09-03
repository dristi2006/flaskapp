from flask import Flask, render_template, request, redirect, url_for
import csv
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'devkey')

DATA_CSV = os.path.join(os.path.dirname(__file__), 'data.csv')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/form', methods=['GET', 'POST'])
def form():
    if request.method == 'POST':
        # Read POSTed form data
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        number = request.form.get('number', '').strip()

        # Redirect to the same route using GET to display submitted data
        # (This satisfies: use POST to submit, GET to display)
        return redirect(url_for('form', name=name, email=email, number=number))

    # GET: maybe display submitted data passed as query parameters
    name = request.args.get('name', '')
    email = request.args.get('email', '')
    number = request.args.get('number', '')

    submitted = None
    if name or email or number:
        submitted = {
            'name': name,
            'email': email,
            'number': number
        }

    return render_template('form.html', submitted=submitted)

@app.route('/data')
def data():
    # Read CSV and return list of dicts
    rows = []
    try:
        with open(DATA_CSV, newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for r in reader:
                rows.append(r)
    except FileNotFoundError:
        rows = []

    return render_template('data.html', rows=rows)

if __name__ == '__main__':
    # Local development server
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)), debug=True)
