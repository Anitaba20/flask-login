from flask import Flask
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user

app = Flask(__name__)
app.secret_key = "tajny_kluc"

login_manager = LoginManager()
login_manager.init_app(app)


# model používateľa
class User(UserMixin):
    def __init__(self, id):
        self.id = id


# načítanie používateľa
@login_manager.user_loader
def load_user(user_id):
    return User(user_id)


# prihlásenie
@app.route("/login")
def login():
    user = User(1)
    login_user(user)
    return "Používateľ prihlásený"


# chránená stránka
@app.route("/dashboard")
@login_required
def dashboard():
    return "Iba pre prihlásených"


# odhlásenie
@app.route("/logout")
@login_required
def logout():
    logout_user()
    return "Odhlásený"


if __name__ == '__main__':
    app.run()