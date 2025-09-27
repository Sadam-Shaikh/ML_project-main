from flask import Flask, render_template

app = Flask(__name__, template_folder='src/templates', static_folder='src/static')

@app.route('/')
def index():
    return "<h1>Myntra Review Analyzer</h1><p>The application is running correctly on localhost!</p>"

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)