from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "secret123"

applications = {}

ADMIN_USERNAME = "princeisadmin"
ADMIN_PASSWORD = "adminisprince"

@app.route("/")
def home():
    return render_template("index.html", page="register")

@app.route("/applicant_login_page")
def applicant_login_page():
    return render_template("index.html", page="applicant_login")

@app.route("/admin_login_page")
def admin_login_page():
    return render_template("index.html", page="admin_login")

@app.route("/register", methods=["POST"])
def register():
    username = request.form.get("username", "").strip()
    password = request.form.get("password", "").strip()
    name = request.form.get("name", "").strip()
    age = request.form.get("age", "").strip()
    address = request.form.get("address", "").strip()
    qualifications = request.form.get("qualifications", "").strip()

    if not username or not password or not name or not age or not address or not qualifications:
        flash("All fields are required!", "error")
        return redirect(url_for("home"))

    if not age.isdigit():
        flash("Age must be a number!", "error")
        return redirect(url_for("home"))

    if username in applications:
        flash("Username already exists!", "error")
        return redirect(url_for("home"))

    applications[username] = {
        "password": password,
        "name": name,
        "age": age,
        "address": address,
        "qualifications": qualifications
    }

    flash("Successfully registered!", "success")
    return redirect(url_for("home"))

@app.route("/applicant_login", methods=["POST"])
def applicant_login():
    username = request.form.get("username", "").strip()
    password = request.form.get("password", "").strip()

    if username in applications and applications[username]["password"] == password:
        return redirect(url_for("applicant_dashboard", username=username))

    flash("Invalid login!", "error")
    return redirect(url_for("applicant_login_page"))

@app.route("/applicant_dashboard/<username>")
def applicant_dashboard(username):
    if username not in applications:
        flash("User not found!", "error")
        return redirect(url_for("home"))
    return render_template("index.html", page="applicant_dashboard", username=username, application=applications[username])

@app.route("/applicant_edit/<username>")
def applicant_edit(username):
    if username not in applications:
        flash("User not found!", "error")
        return redirect(url_for("home"))
    return render_template("index.html", page="applicant_edit", username=username, application=applications[username])

@app.route("/applicant_update/<username>", methods=["POST"])
def applicant_update(username):
    name = request.form.get("name", "").strip()
    age = request.form.get("age", "").strip()
    address = request.form.get("address", "").strip()
    qualifications = request.form.get("qualifications", "").strip()

    if not name or not age or not address or not qualifications:
        flash("All fields are required!", "error")

        return render_template("index.html", page="applicant_edit", username=username, application={
            "name": name,
            "age": age,
            "address": address,
            "qualifications": qualifications
        })

    if not age.isdigit():
        flash("Age must be a number!", "error")
        return render_template("index.html", page="applicant_edit", username=username, application={
            "name": name,
            "age": age,
            "address": address,
            "qualifications": qualifications
        })

    applications[username].update({
        "name": name,
        "age": age,
        "address": address,
        "qualifications": qualifications
    })

    flash("Application updated successfully!", "success")
    return redirect(url_for("applicant_dashboard", username=username))

@app.route("/admin_login", methods=["POST"])
def admin_login():
    username = request.form.get("username", "").strip()
    password = request.form.get("password", "").strip()

    if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
        return redirect(url_for("admin_dashboard"))

    flash("Invalid admin login!", "error")
    return redirect(url_for("admin_login_page"))

@app.route("/admin_dashboard")
def admin_dashboard():
    return render_template("index.html", page="admin", applications=applications)

@app.route("/delete/<username>")
def delete_application(username):
    if username in applications:
        applications.pop(username)
        flash("Application deleted successfully!", "success")
    return redirect(url_for("admin_dashboard"))

@app.route("/edit/<username>")
def edit_application(username):
    if username not in applications:
        flash("User not found!", "error")
        return redirect(url_for("admin_dashboard"))
    return render_template("index.html", page="edit", username=username, application=applications[username])

@app.route("/admin_update/<username>", methods=["POST"])
def admin_update(username):
    name = request.form.get("name", "").strip()
    age = request.form.get("age", "").strip()
    address = request.form.get("address", "").strip()
    qualifications = request.form.get("qualifications", "").strip()

    if not name or not age or not address or not qualifications:
        flash("All fields required!", "error")
        return render_template("index.html", page="edit", username=username, application={
            "name": name,
            "age": age,
            "address": address,
            "qualifications": qualifications
        })

    applications[username].update({
        "name": name,
        "age": age,
        "address": address,
        "qualifications": qualifications
    })

    flash("Updated successfully!", "success")
    return redirect(url_for("admin_dashboard"))

@app.route("/logout")
def logout():
    flash("Logged out successfully!", "success")
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)