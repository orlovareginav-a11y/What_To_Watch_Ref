from importlib import import_module

from flask import Flask
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy
from settings import Config

app = Flask(__name__)
app.config.from_object(Config)
db = SQLAlchemy(app)
migrate = Migrate(app, db)

for module in ('cli_commands', 'error_handlers', 'views'):
    import_module(f'.{module}', __name__)
