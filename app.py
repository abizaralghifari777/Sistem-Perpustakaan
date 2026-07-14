import os
from flask import Flask, render_template, request, redirect, session, jsonify

import auth
import database

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-secret-change-me")


@app.route("/")
def index():
    return render_template("index.html")


# -------------------- Auth (Admin) --------------------
@app.route("/admin/login", methods=["GET"])
def admin_login_page():
    return render_template("admin_login.html")


@app.route("/admin/login", methods=["POST"])
def admin_login_action():
    username = request.form.get("username", "").strip()
    password = request.form.get("password", "").strip()

    if auth.login(username, password):
        session["is_admin"] = True
        return redirect("/admin")

    return render_template(
        "admin_login.html",
        error="Username atau Password salah.",
        username=username,
    )


@app.route("/admin/logout")
def admin_logout():
    session.pop("is_admin", None)
    return redirect("/")


def require_admin():
    if not session.get("is_admin"):
        return False
    return True


# -------------------- Pages --------------------
@app.route("/admin")
def admin_page():
    if not require_admin():
        return redirect("/admin/login")
    return render_template("admin.html")


@app.route("/pengunjung")
def pengunjung_page():
    return render_template("pengunjung.html")


# -------------------- API --------------------
@app.route("/api/books", methods=["GET"])
def api_list_books():
    df = database.tampilkan_semua()
    records = df.to_dict(orient="records")
    return jsonify(records)


@app.route("/api/books/search", methods=["GET"])
def api_search_books():
    q = request.args.get("q", "").strip()
    hasil = database.cari_buku(q) if q else database.tampilkan_semua()
    return jsonify(hasil.to_dict(orient="records"))


@app.route("/api/login", methods=["POST"])
def api_login():
    data = request.get_json(silent=True) or {}
    username = str(data.get("username", "")).strip()
    password = str(data.get("password", "")).strip()

    if auth.login(username, password):
        session["is_admin"] = True
        return jsonify({"ok": True})

    return jsonify({"ok": False, "message": "Invalid credentials"}), 401


@app.route("/api/books", methods=["POST"])
def api_add_book():
    if not require_admin():
        return jsonify({"ok": False, "message": "Unauthorized"}), 401

    data = request.get_json(silent=True) or {}
    kode = str(data.get("Kode", "")).strip()
    judul = str(data.get("Judul", "")).strip()
    penulis = str(data.get("Penulis", "")).strip()
    kategori = str(data.get("Kategori", "")).strip()
    rak = str(data.get("Rak", "")).strip()
    status = str(data.get("Status", "")).strip()

    if not kode:
        return jsonify({"ok": False, "message": "Kode wajib"}), 400

    if database.kode_sudah_ada(kode):
        return jsonify({"ok": False, "message": "Kode sudah ada"}), 409

    database.tambah_buku(kode, judul, penulis, kategori, rak, status)
    return jsonify({"ok": True})


@app.route("/api/books/<kode>", methods=["PUT"])
def api_edit_book(kode):
    if not require_admin():
        return jsonify({"ok": False, "message": "Unauthorized"}), 401

    data = request.get_json(silent=True) or {}
    judul = str(data.get("Judul", "")).strip()
    penulis = str(data.get("Penulis", "")).strip()
    kategori = str(data.get("Kategori", "")).strip()
    rak = str(data.get("Rak", "")).strip()
    status = str(data.get("Status", "")).strip()

    ok = database.edit_buku(kode, judul, penulis, kategori, rak, status)
    if not ok:
        return jsonify({"ok": False, "message": "Kode tidak ditemukan"}), 404

    return jsonify({"ok": True})


@app.route("/api/books/<kode>", methods=["DELETE"])
def api_delete_book(kode):
    if not require_admin():
        return jsonify({"ok": False, "message": "Unauthorized"}), 401

    ok = database.hapus_buku(kode)
    if not ok:
        return jsonify({"ok": False, "message": "Kode tidak ditemukan"}), 404

    return jsonify({"ok": True})


if __name__ == "__main__":
    # ensure files exist
    database.buat_database()
    auth.buat_database_admin()

    # default for local dev
    port = int(os.environ.get("PORT", "5000"))
    app.run(host="0.0.0.0", port=port, debug=True)

