#Importa de un paquete llamado, una clase llamada flask
from flask import Flask, render_template
from entities.animal import Animal
from entities.cars import Cars
app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/animals')
def animals():
    animals=Animal.get_list()
    return render_template('animals.html', animals = animals)
@app.route('/cars')
def cars():
    cars= Cars.get_cars()
    return render_template('carros.html', cars = cars)

if __name__ == '__main__':
    app.run()