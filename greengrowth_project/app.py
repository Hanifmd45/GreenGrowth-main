import os

import pymysql
from flask import Flask, g, render_template, url_for
from dotenv import load_dotenv

pymysql.install_as_MySQLdb()

from .controllers.auth.routes import auth_bp
from .controllers.user.dashboard_user import user_bp
from .controllers.admin.dashboard_admin import admin_bp
from .controllers.admin.program_admin import program_bp
from .controllers.admin.artikel import artikel_bp
from .controllers.admin.lowongan_admin import lowongan_bp
from .controllers.admin.laporan import laporan_bp
from .controllers.admin.statistik import statistik_bp
from .controllers.admin.lamaran import lamaran_admin_bp
from .controllers.user.artikel import artikel_user_bp
from .controllers.user.profile import profile_user_bp as profil_bp
from .controllers.user.program import program_user_bp
from .controllers.user.lowongan import lowongan_user_bp
from .controllers.user.lamaran import lamaran_user_bp

# Load this project's .env even when the process starts outside the project directory.
load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))

app = Flask(__name__)

app.secret_key = os.environ.get("SECRET_KEY")
if not app.secret_key:
    raise RuntimeError(
        "SECRET_KEY belum diset. Set Environment Variable SECRET_KEY pada Vercel."
    )


def _env(*keys: str, default: str | None = None) -> str | None:
    for key in keys:
        value = os.environ.get(key)
        if value is not None and value != "":
            return value
    return default


app.config["MYSQL_HOST"] = _env("MYSQL_HOST", "MYSQLHOST", default="localhost")
app.config["MYSQL_PORT"] = int(_env("MYSQL_PORT", "MYSQLPORT", default="3306") or "3306")
app.config["MYSQL_USER"] = _env("MYSQL_USER", "MYSQLUSER", default="root")
app.config["MYSQL_PASSWORD"] = _env("MYSQL_PASSWORD", "MYSQLPASSWORD", default="")
app.config["MYSQL_DB"] = _env("MYSQL_DB", "MYSQLDATABASE", default="greengrowth")


class MySQL:
    """Small Flask-MySQLdb-compatible wrapper backed by PyMySQL.

    A connection is created once per request/app context, reused by all models,
    and closed automatically during teardown. PyMySQL is pure Python and avoids
    the native mysqlclient build dependency on Vercel.
    """

    def __init__(self, application=None):
        self.application = application
        if application is not None:
            self.init_app(application)

    def init_app(self, application):
        @application.teardown_appcontext
        def close_connection(error=None):
            connection = g.pop("greengrowth_mysql_connection", None)
            if connection is not None:
                connection.close()

    @property
    def connection(self):
        connection = g.get("greengrowth_mysql_connection")
        if connection is None:
            ssl_config = None
            mysql_ssl = _env("MYSQL_SSL", "MYSQLSSL", default="")
            if mysql_ssl:
                ssl_ca = _env("MYSQL_SSL_CA", "MYSQLSSLCA")
                ssl_config = {"check_hostname": False}
                if ssl_ca:
                    ssl_config["ca"] = ssl_ca

            connection = pymysql.connect(
                host=app.config["MYSQL_HOST"],
                port=app.config["MYSQL_PORT"],
                user=app.config["MYSQL_USER"],
                password=app.config["MYSQL_PASSWORD"],
                database=app.config["MYSQL_DB"],
                charset="utf8mb4",
                autocommit=False,
                connect_timeout=10,
                read_timeout=30,
                write_timeout=30,
                ssl=ssl_config,
                cursorclass=pymysql.cursors.Cursor,
            )
            g.greengrowth_mysql_connection = connection
        else:
            connection.ping(reconnect=True)
        return connection


mysql = MySQL(app)

# File upload config
app.config['UPLOAD_FOLDER'] = os.path.join('static', 'uploads')
app.config['MAX_CONTENT_LENGTH'] = 5 * 1024 * 1024  # 5 MB
app.config['ALLOWED_EXTENSIONS'] = {'png', 'jpg', 'jpeg', 'gif'}

# Blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(user_bp)
app.register_blueprint(admin_bp) 
app.register_blueprint(program_bp) 
app.register_blueprint(artikel_bp)
app.register_blueprint(lowongan_bp)
app.register_blueprint(laporan_bp)
app.register_blueprint(artikel_user_bp)
app.register_blueprint(profil_bp)
app.register_blueprint(program_user_bp)
app.register_blueprint(lowongan_user_bp)
app.register_blueprint(lamaran_user_bp)
app.register_blueprint(statistik_bp)
app.register_blueprint(lamaran_admin_bp)

@app.route('/')
def home():
    return render_template('homepage/home.html')


# Handle oversize uploads gracefully
from werkzeug.exceptions import RequestEntityTooLarge

@app.errorhandler(RequestEntityTooLarge)
def handle_large_file(error):
    from flask import flash, redirect, request
    flash('File terlalu besar (max 5MB).', 'error')
    return redirect(request.referrer or url_for('home'))

