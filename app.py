from flask import Flask, render_template, request, jsonify, url_for, redirect, flash, make_response
from minimax import find_best_move
import chess
from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin, login_required, login_user, LoginManager, logout_user, current_user
from wtforms import StringField, PasswordField, SubmitField, EmailField
from wtforms.validators import InputRequired, Length, Email, EqualTo, ValidationError
from flask_wtf import FlaskForm
from flask_bcrypt import Bcrypt
from auth.utils import nocache

board = chess.Board()
app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SECRET_KEY'] = 'secretkey'
db = SQLAlchemy(app)
bcrypt = Bcrypt(app)

#----- LOGIN MANAGER -----#

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

#----- CLASSES -----#

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)  # ID único
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(120), nullable=False)  # Armazene hashed!

class LoginForm(FlaskForm):
    username = StringField(validators=[InputRequired(), Length(min=4, max=20)])
    password = PasswordField(validators=[InputRequired()])
    submit = SubmitField('Entrar')

class RegisterForm(FlaskForm):
    username = StringField(validators=[InputRequired(), Length(min=4, max=20)])
    email = StringField(validators=[InputRequired(), Email()])
    password = PasswordField(validators=[InputRequired()])
    submit = SubmitField('Salvar')

    def validate_username(self, username):
        existing_user_username = User.query.filter_by(username=username.data).first()
        if existing_user_username: raise ValidationError("Esse nome de usuário já existe. Por favor, escolha outro.")

#---------AUTH---------#

@app.route('/login', methods = ['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username = form.username.data).first()
        if user:
            if bcrypt.check_password_hash(user.password, form.password.data):
                login_user(user)
                return redirect(url_for('home'))
            else:
                flash("Usuário ou senha inválidos", "danger")
    return render_template('login.html', form = form)

@app.route('/register', methods = ['GET', 'POST'])
def register():
    form = RegisterForm()

    if form.validate_on_submit():
        hashed_password = bcrypt.generate_password_hash(form.password.data)
        new_user = User(username = form.username.data, email=form.email.data, password = hashed_password)
        db.session.add(new_user)
        db.session.commit()
        return redirect(url_for('login'))


    return render_template('register.html', form = form)

@app.route('/logout', methods = ['GET', 'POST'])
@login_required
def logout():
    logout_user()
    return redirect(url_for('home'))

#---------AUTH---------#


@app.route('/')
def home():
    return render_template('index.html')

@app.route('/tic_tac_toe')
@login_required
@nocache
def tic_tac_toe():
    return render_template('tic_tac_toe.html')

@app.route('/tic_tac_toe/move', methods=['POST'])
def tic_tac_toe_move():
    data = request.get_json()
    board = data['board']
    difficulty = data.get('difficulty', 'hard')  # Padrão: difícil
    move = find_best_move(board, difficulty)
    return jsonify({'move': move})

@app.route("/chess")
def index():
    # envia posição em FEN para o frontend (inicialmente padrão)
    return render_template("chess.html")

@app.route('/checkers')
def checkers():
    return render_template('checkers.html')


if __name__ == '__main__':
    app.run(debug=True)