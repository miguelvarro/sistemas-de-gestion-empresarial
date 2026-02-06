from flask import Flask, request
from mifuncion import miInterfaz

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    return miInterfaz("interfaz.xml")

if __name__ == '__main__':
    app.run(debug=True)
