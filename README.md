
cd /home/garciaelb/projetos/lab-flask

python3 -m venv venv

# Ativar o ambiente virtual
source venv/bin/activate

pip install flask


pip list

    Package      Version
    ------------ -------
    blinker      1.9.0
    click        8.2.1
    Flask        3.1.2
    itsdangerous 2.2.0
    Jinja2       3.1.6
    MarkupSafe   3.0.2
    pip          22.0.2
    setuptools   59.6.0
    Werkzeug     3.1.3


pip freeze > requirements.txt


# Desativar o ambiente virtual
deactivate


# Para instalar dependências de um requirements.txt:
pip install -r requirements.txt


python app.py

