import pandas as pd
from flask import Flask, render_template, request
from flask_paginate import Pagination

app = Flask(__name__)

@app.route("/")
def hello_world():
   return "<p>Hello, <a href='/contributions'>World!</a></p>"


@app.route("/contributions")
def contributions():
    df = pd.read_csv("disney_money.csv")
    df["paid_by_id"] = df["paid_by_id"].fillna(0).astype(int) #because they were floats before because of the NAs so we gotta make those integers and intergers cant have NA
    contributions = df.to_dict('records')

    PER_PAGE = 20
    current_page = int(request.args.get('page', 1))
    start = PER_PAGE * current_page - PER_PAGE
    end = PER_PAGE * current_page

    contributions = contributions[start:end]

    pagination = Pagination(total=df.shape[0],
                            page=current_page,
                            per_page=PER_PAGE)

    return render_template(
        'finance.html',
        contributions=contributions,
        pagination=pagination
    )

@app.route("/contributions/<int:paid_by_id>")
def powerplant(paid_by_id):
    df = pd.read_csv("disney_money.csv")
    matching_rows = df[df['paid_by_id'] == paid_by_id]

    paid_by = matching_rows.to_dict('records')[0]
    
    return render_template(
        'contributer.html',
        paid_by=paid_by
    )