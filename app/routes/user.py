from flask import Blueprint,render_template,redirect,url_for,flash 
from app.forms.UserForm import RegisterForm,LoginForm 
from app.models.User import User 
from app.extensions import db 
from flask_login import login_user,login_required,logout_user 

auth_bp = Blueprint('auth',__name__,template_folder="templates")

@auth_bp.route('/register',methods=["GET","POST"])
def register():
    form = RegisterForm()
    if form.validate_on_submit():
        if User.query.filter_by(email=form.email.data).first():
            flash("Email Already Registered.")
            return redirect(url_for('auth.register'))
        
        user = User(email=form.email.data)
        user.set_password(form.password.data)

        db.session.add(user)
        db.session.commit()

        flash("Account created successfully. Please Login")
        return redirect(url_for('auth.login'))
    
    return render_template('user/register.html',form=form)


@auth_bp.route('/login',methods=["GET","POST"])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()

        if user and user.check_password(form.password.data):
            login_user(user)
            return redirect(url_for('auth.dashboard'))
        
        flash('invalid email and password')
        return redirect(url_for('auth.login'))  
    return render_template('user/login.html',form=form)


@auth_bp.route('/dashboard')
@login_required 
def dashboard():
    return "welcome ! You are logged in!"


@auth_bp.route('/logout')
def logout():
    logout_user()
    return redirect(url_for('auth.login'))

