from flask import Flask, request
#commmmm
app = Flask(__name__)

@app.route('/greet')
def greet():
    name = request.args.get('name')
    # Aceasta este o vulnerabilitate XSS (Cross-Site Scripting)
    return "<h1>Hell o %s</h1>" % name 

if __name__ == "__main__":
    app.run()
