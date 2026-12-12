from email import message
import os
from dotenv import load_dotenv
from flask_sqlalchemy import SQLAlchemy
load_dotenv()
from flask import Flask, redirect , render_template
from uuid import UUID
from flask import request,url_for,flash,session
from users.routes import user_bp
from products.routes import product_bp

app=Flask(__name__)
app.config['SECRET_KEY']=os.getenv("SECRET_KEY")

app.register_blueprint(user_bp)
app.register_blueprint(product_bp)

app.config["SQLALCHEMY_DATABASE_URI"]="sqlite:///app.db"
db=SQLAlchemy(app)

class User(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    name=db.Column(db.String(100),nullable=False)
    email=db.Column(db.String(100),unique=True,nullable=False)
    age=db.Column(db.Integer,nullable=False)
    
@app.route("/test-db")
def test_db():
    return "Database is working fine"


UPLOAD_FOLDER="uploads"
os.mkdir(UPLOAD_FOLDER) if not os.path.exists(UPLOAD_FOLDER) else None
@app.route("/upload",methods=["GET","POST"])
def upload():
    if request.method=="GET":
        return render_template("upload.html")
    else:
        file=request.files.get("file")
        if not file:
            flash("No file selected","danger")
            return redirect(url_for("upload"))
        if file.filename=="":
            flash("No file selected","danger")
            return redirect(url_for("upload"))
        file.save(os.path.join(UPLOAD_FOLDER, file.filename))
        flash("File uploaded successfully","success")
        return redirect(url_for("upload"))

@app.errorhandler(404)
def not_found(error):
    return render_template("404.html"),404

@app.errorhandler(500)
def internal_error(error):
    return render_template("500.html"),500\
        
# @app.route("/test-500")
# def test_500():
#     r=10/0
#     return r

@app.route("/login",methods=["GET","POST"])
def login():
    session["name"]="Samir"
    return "Login Successful"

@app.route("/dashboard")
def dashboard():
    name=session.get("name")
    if not name:
        return redirect(url_for("login"))
    return f"Welcome to the dashboard, {name}"

@app.route("/logout")
def logout():
    session.pop("name", None)
    return "You have been logged out."

@app.route("/")
def home():
    return render_template("index.html")    
@app.route("/about")
def about():
    return render_template("about.html")
@app.route("/contact",methods=["GET","POST"])
def contact():
    if request.method=="POST":
        name=request.form.get("name", "").strip()
        email=request.form.get("email", "").strip()
        
        mobile=request.form.get("mobile", "").strip()
        age=request.form.get("age", "").strip()
        
        if not name:
            flash("Name is required","danger")
            return render_template("contact.html",email=email,message=message,mobile=mobile,age=age)
        if not email:
            flash("Email is required","danger")
            return render_template("contact.html",name=name ,message=message,mobile=mobile,age=age)
       
        if not mobile:
            flash("Mobile is required","danger")
            return render_template("contact.html",name=name,email=email,message=message,mobile=mobile,age=age)
        if not age:
            flash("Age is required","danger")
            return render_template("contact.html",name=name,email=email,message=message,mobile=mobile,age=age)
        if not age.isdigit():
            flash("Age must be a number","danger")
            return render_template("contact.html",name=name,email=email,message=message,mobile=mobile,age=age)
            
        if not mobile.isdigit():
            flash("Mobile number must be a number","danger")
            return render_template("contact.html",name=name,email=email,message=message,mobile=mobile,age=age)
    
        if not email.endswith("@gmail.com"):
            flash("Email must be a valid Gmail address","danger")
            return render_template("contact.html",name=name,email=email,message=message,mobile=mobile,age=age)
        # msg="Form submitted successfully"
        flash("Form submitted successfully","success")
        return redirect(url_for("home"))
    

    else:
        return render_template("contact.html")



    # is_Logged_in=True
    # names=["Samir","Rafi","Rana","Sakib","Rasel","Riyad"]
    # student={
    #     "name":"Samir",
    #     "location":"Dhaka",
    #     "x":10,
    #     "y":30
    # }
    # return render_template("index.html",is_Logged_in=is_Logged_in,names=names,student=student)
    
    
    # name="Samir"
    # location="Dhaka"
    # x=10
    # y=30
    # courses=["Python","Java","C++","JavaScript"]
    # return render_template("index.html",name=name,location=location,x=x,y=y,courses=courses)





# @app.route("/")
# def home():
#     return "Hello Flask"

# @app.route("/contact")
# def contact():
#     return "Contact Page"

# @app.route("/about")
# def about():
#     return "About Page"

# @app.route("/users")
# def users():
#     return "User Page"

# @app.route("/users/<string:name>")
# def users_name(name):
#     return f"Hello {name}"

# @app.route("/users/<name>/<course>")
# def student(name, course):
#     return f"Hello {name}, you are enrolled in {course}"


# @app.route("/users/<int:id>")
# def user(id):
#     return f"User ID: {id}"

# @app.route("/price/<float:price>")
# def price(price):
#     return f"Price: ${price:.2f}"

# @app.route("/files/<path:file_path>")
# def files(file_path):
#     return f"File Path: {file_path}"  

# @app.route("/user/<uuid:user_id>")
# def userid(user_id):
#     return f"User ID: {user_id}"


# @app.route("/search")
# def search():
#     name=request.args.get("name","Guest")
#     location=request.args.get("location","Unknown")
#     return f"Search Result for: {name} and location is {location}"
    






if __name__=="__main__":
    print(app.url_map)

    app.run(debug=os.getenv("DEBUG"))

