from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# =====================
# DATA SEMENTARA
# =====================

bookings = []

users = [
    {
        "nama": "Administrator",
        "email": "admin@gmail.com",
        "role": "Admin"
    },
    {
        "nama": "User",
        "email": "user@gmail.com",
        "role": "User"
    }
]

kategori_list = [
    "Lapangan Volly 1",
    "Lapangan Volly 2",
    "Lapangan Volly 3",
    "Lapangan Volly 4"
]

# =====================
# LOGIN
# =====================

@app.route('/')
def login():
    return render_template('login.html')

@app.route('/proses_login', methods=['POST'])
def proses_login():

    email = request.form['email']
    password = request.form['password']

    if email == "admin@gmail.com" and password == "admin123":
        return redirect('/admin')

    elif email == "user@gmail.com" and password == "user123":
        return redirect('/dashboard')

    return redirect('/')

# =====================
# DASHBOARD USER
# =====================

@app.route('/dashboard')
def dashboard():

    return render_template(
        'dashboard.html',
        total_booking=len(bookings)
    )

# =====================
# BOOKING
# =====================

@app.route('/booking', methods=['GET', 'POST'])
def booking():

    if request.method == 'POST':

        nama = request.form['nama']
        kategori = request.form['kategori']
        tanggal = request.form['tanggal']
        jam = request.form['jam']

        bookings.append({
            'nama': nama,
            'kategori': kategori,
            'tanggal': tanggal,
            'jam': jam
        })

        return redirect('/riwayat')

    return render_template(
        'booking.html',
        kategori_list=kategori_list
    )

# =====================
# RIWAYAT
# =====================

@app.route('/riwayat')
def riwayat():

    return render_template(
        'riwayat.html',
        bookings=bookings
    )

# =====================
# ADMIN
# =====================

@app.route('/admin')
def admin():

    return render_template(
        'admin.html',
        bookings=bookings,
        total_booking=len(bookings),
        total_user=len(users),
        total_kategori=len(kategori_list)
    )

# =====================
# USER LIST
# =====================

@app.route('/userlist')
def userlist():

    return render_template(
        'userlist.html',
        users=users
    )

# =====================
# KATEGORI
# =====================

@app.route('/kategori')
def kategori():

    return render_template(
        'kategori.html',
        kategori_list=kategori_list
    )

# =====================
# JADWAL
# =====================

@app.route('/jadwal')
def jadwal():
    return render_template('jadwal.html')

# =====================

if __name__ == "__main__":
    app.run(debug=True)