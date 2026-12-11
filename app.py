from flask import Flask , render_template
from uuid import UUID
from flask import request

app=Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")    
@app.route("/about")
def about():
    return render_template("about.html")
@app.route("/contact")
def contact():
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
    app.run(debug=True)

