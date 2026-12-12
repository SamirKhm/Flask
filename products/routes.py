from flask import Blueprint, render_template, request, redirect, url_for, flash, session

product_bp=Blueprint("products",__name__)

@product_bp.route("/products")
def products():
    return render_template("products.html")