from flask import Flask, render_template, flash, redirect, url_for
from forms import LeaveApplicationForm

app = Flask(__name__)
app.secret_key = "secret123"

@app.route("/leave", methods=["GET", "POST"])
def leave():
    form = LeaveApplicationForm()
    if form.validate_on_submit():
        days = (form.end_date.data - form.start_date.data).days + 1
        flash(f"{form.name.data}, your leave is approved for {days} days.", "success")
        return redirect(url_for("leave"))
    return render_template("leave.html", form=form)

if __name__ == "__main__":
    app.run(debug=True)
