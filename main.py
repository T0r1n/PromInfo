from flask import Flask,  render_template

app = Flask(__name__)

@app.route('/blocked')
def block_profile():
    return render_template('blocked.html')

@app.route('/error')
def error_page():
    return render_template('error.html')

@app.route('/server_work')
def server_work():
    return render_template('server_work.html')

@app.route('/contacts')
def contact():
    return render_template('contacts.html')

@app.route('/worker')
def user():
    return render_template('user.html')

@app.route('/company')
def company():
    return render_template('comps.html')

@app.route('/')
def main():
    return render_template('main.html')

@app.errorhandler(404)
def page_not_found(error):
    return render_template('404.html'), 404


if __name__ == '__main__':
    app.run(debug=True)