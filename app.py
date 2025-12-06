from flask import Flask, request, render_template, session, redirect, url_for
import os

app = Flask(__name__)

# --- إعدادات الأمان ---
app.secret_key = "my_secret_key_123"
ADMIN_USER = "admin"
ADMIN_PASS = "123456"

# ملفات البيانات
DATA_FILE = "data.txt"
REFS_FILE = "refs.txt"

# --- المسارات (Routes) ---

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = request.form.get("username")
        password = request.form.get("password")
        if user == ADMIN_USER and password == ADMIN_PASS:
            session['logged_in'] = True
            return redirect("/")
        else:
            return "بيانات خطأ! <a href='/login'>عودة</a>"
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.pop('logged_in', None)
    return redirect("/")

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        new_data = request.form.get("data_input")
        if new_data:
            with open(DATA_FILE, "a", encoding="utf-8") as f:
                f.write(new_data + "\n")
    
    saved_data = []
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            saved_data = f.readlines()
    saved_data = [x.strip() for x in saved_data if x.strip()]
    saved_data.reverse()

    return render_template("index.html", saved_data=saved_data)

@app.route("/delete_note/<int:index>")
def delete_note(index):
    if not session.get('logged_in'): return redirect("/")
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            lines = f.readlines()
        if 0 <= index < len(lines):
            del lines[index]
            with open(DATA_FILE, "w", encoding="utf-8") as f:
                f.writelines(lines)
    return redirect("/")

# --- صفحة المنهجية (الجديدة) ---
@app.route("/methodology")
def methodology():
    return render_template("methodology.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
