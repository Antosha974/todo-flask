from flask import Flask, render_template, request, redirect, url_for, flash
from models import db_init, all_tasks, add_task, get_task, update_task, delete_task, toggle_done

app = Flask(__name__)
app.config["SECRET_KEY"] = "dev-secret"

db_init()

@app.route("/", methods=["GET", "POST"])
def index():
    q = request.args.get("q", "").strip()
    tasks = all_tasks(q)
    return render_template("index.html", tasks=tasks, q=q)

@app.route("/add", methods=["POST"])
def add():
    title = request.form.get("title", "").strip()
    if not title:
        flash("Введите название задачи")
        return redirect(url_for("index"))
    add_task(title)
    return redirect(url_for("index"))

@app.route("/toggle/<int:item_id>")
def toggle(item_id):
    toggle_done(item_id)
    return redirect(url_for("index"))

@app.route("/edit/<int:item_id>", methods=["POST"])
def edit(item_id):
    title = request.form.get("title", "").strip()
    if title:
        update_task(item_id, title)
    return redirect(url_for("index"))

@app.route("/delete/<int:item_id>")
def delete(item_id):
    delete_task(item_id)
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)