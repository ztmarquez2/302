from flask import Flask, request, render_template_string, redirect, url_for
import hashlib
from Crypto.Cipher import AES
import base64

app = Flask(__name__)

# Insecure hardcoded AES key (16 bytes for AES-128)
ENCRYPTION_KEY = b'ThisIsAWeakKey12'

# Simulated in-memory user "database"
users = {}

def pad(text):
    while len(text) % 16 != 0:
        text += ' '
    return text

def encrypt_data(data):
    cipher = AES.new(ENCRYPTION_KEY, AES.MODE_ECB)
    padded = pad(data)
    encrypted = cipher.encrypt(padded.encode('utf-8'))
    return base64.b64encode(encrypted).decode('utf-8')

def decrypt_data(enc_data):
    cipher = AES.new(ENCRYPTION_KEY, AES.MODE_ECB)
    decoded = base64.b64decode(enc_data)
    decrypted = cipher.decrypt(decoded).decode('utf-8')
    return decrypted.strip()

@app.route('/')
def index():
    return render_template_string("""
        <h1>Welcome</h1>
        <a href='/register'>Register</a> | <a href='/login'>Login</a>
    """)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        secret = request.form['secret']
        
        # Insecure MD5 hash without salting
        password_hash = hashlib.md5(password.encode()).hexdigest()
        encrypted_secret = encrypt_data(secret)
        
        users[username] = {
            'password': password_hash,
            'secret': encrypted_secret
        }
        return redirect(url_for('login'))

    return render_template_string("""
        <h2>Register</h2>
        <form method="POST">
            Username: <input name="username"><br>
            Password: <input type="password" name="password"><br>
            Secret Info: <input name="secret"><br>
            <input type="submit" value="Register">
        </form>
    """)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        password_hash = hashlib.md5(password.encode()).hexdigest()

        user = users.get(username)
        if user and user['password'] == password_hash:
            secret = decrypt_data(user['secret'])
            return render_template_string(f"""
                <h2>Welcome, {username}!</h2>
                <p>Your secret: {secret}</p>
                <a href="/">Home</a>
            """)
        return "Login failed."

    return render_template_string("""
        <h2>Login</h2>
        <form method="POST">
            Username: <input name="username"><br>
            Password: <input type="password" name="password"><br>
            <input type="submit" value="Login">
        </form>
    """)

if __name__ == '__main__':
    app.run(debug=True)
