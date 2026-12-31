from flask import flask
app = flask(__name__)
@app.route('/')
def home():
  return"Welcome to lab1"
if __name__=='__main__':
  app.run(host='0.0.0.0',Port=5000)
