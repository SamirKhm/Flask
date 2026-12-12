from flask import Blueprint,render_template, request, redirect, url_for, flash, session

user_bp=Blueprint("users",__name__,
                  url_prefix="/users")

@user_bp.route("/profile")
def users():
    return render_template("users.html")