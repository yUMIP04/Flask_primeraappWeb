from flask import Flask


app = Flask(__name__)

@app.route('/')

def primera_ruta():
    return 'Bienvenido a la primera ruta'

@app.route('/about')

def segunda_ruta():
    return 'Bienvenido a la segunda pestaña'