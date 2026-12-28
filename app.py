"""Maryland Greek Independence Day Parade website."""
from flask import Flask, redirect, render_template, url_for

app = Flask(__name__)

# Update these once a year.
EVENT = {
    "iso": "2027-04-04T14:00:00-04:00",
    "date": "Sunday, April 4, 2027",
    "time": "2:00 PM",
    "anniversary": "206th",
    "phone": "443-267-4735",
    "email": "info@greekparade.com",
}


@app.context_processor
def shared():
    return {"event": EVENT}


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/donate")
def donate():
    return render_template("donate.html")


@app.route("/register")
def register():
    return render_template("register.html")


@app.route("/guidelines")
def guidelines():
    return render_template("guidelines.html")


@app.route("/contact")
def contact():
    return render_template("contact.html")


# Old addresses, so existing bookmarks and search results keep working.
OLD_URLS = {
    "/index.html": "home", "/index.htm": "home", "/main.htm": "home", "/home.htm": "home",
    "/Donations/": "donate", "/Donations/index.html": "donate",
    "/Registration/": "register", "/Registration/index.htm": "register", "/Registration/index.html": "register",
    "/instructions/": "guidelines", "/instructions/index.htm": "guidelines",
    "/contactus/": "contact", "/contactus/index.htm": "contact",
}
for old, new in OLD_URLS.items():
    app.add_url_rule(old, old, lambda new=new: redirect(url_for(new), code=301))


@app.route("/PDFs/Donation_Form_2027.pdf")
def old_form():
    return redirect(url_for("static", filename="docs/Donation_Form_2027.pdf"))


@app.route("/Multimedia/print/101ways.pdf")
def old_article():
    return redirect(url_for("static", filename="docs/101ways.pdf"))


if __name__ == "__main__":
    app.run(port=5000)
