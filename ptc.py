import binascii
from datetime import timedelta

from flask import Flask
import os
from enum import Enum

from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy

FILE_NAME_DB = "havrakab"
havrakab = Flask(FILE_NAME_DB, template_folder=os.path.join("client", "pages"),
                  static_folder=os.path.join("client", "static"))


havrakab.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{FILE_NAME_DB}.db"
havrakab.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False  # // default
havrakab.config['PERMANENT_SESSION_LIFETIME'] = timedelta(days=30)
havrakab.config["TEMPLATES_AUTO_RELOAD"] = True
havrakab.jinja_env.auto_reload = True
havrakab.secret_key = binascii.hexlify(os.urandom(8)).decode()
havrakab_db = SQLAlchemy(havrakab)
migrate = Migrate(havrakab, havrakab_db)



class ServerConfig:
    DEV_MODE = False
    OTPCODE_MAX_REQUEST = 5
    DOMAIN = 'havraka-bdaka.com'
    URL = "https://"+DOMAIN

    DEFAULT_GPSE = 50
    DEF_wNAME    = FILE_NAME_DB
    DEF_wPWD     = "?"+DEF_wNAME
    COMPANY_NAME        = 'הברקה בדקה'
    APPLICATION_NAME = 'havrakab'


class RoutePagesBase(Enum):

    @property
    def code(self):
        return super().value

    @property
    def path(self):
        return f"/{super().name}"


class RoutePages(RoutePagesBase):

    home = 1<<0
    auth = 1<<1
    dashboard = 1<<2
    create_account = 1<<3
    terms = 1<<4
    subscription = 1<<5
    pov = 1<<6
    public = 1<<7



special_things = [
    "חיטוי מחיידקים",
     "זירוז הייבוש",
     "בישום אחרי ניקוי",
     "הסרת כתמי מים אוכל ולכלוך",
     "חיטוי מלא לריפוד שלכם"
]

