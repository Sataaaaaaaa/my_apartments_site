from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/flat1')
def flat1():
    return render_template('flat1.html')

@app.route('/flat2')
def flat2():
    return render_template('flat2.html')

@app.route('/flat3')
def flat3():
    return render_template('flat3.html')

@app.route('/privacy')
def privacy():
    return render_template('privacy.html')

if __name__ == '__main__':
    app.run(debug=True)