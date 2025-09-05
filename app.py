# app.py
from flask import Flask, render_template

app = Flask(__name__)

# Rota básica
@app.route('/home')
def home():
    return render_template('home.html')

# Rota com template estático
@app.route('/template')
def template():
    return render_template('template.html')

# Rota com template e dados
@app.route('/about')
def about():
    data = {
        'title': 'Sobre Nós',
        'description': 'Esta é uma página sobre nossa empresa.',
        'year': 2025
    }
    return render_template('about.html', **data)

if __name__ == '__main__':
    app.run(debug=True)