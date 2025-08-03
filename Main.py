from flask import Flask, request, render_template_string, redirect, url_for
from DatabaseHandler import init_db, insert_user, get_user
import bcrypt # replaced hashlib with Bcrypt
from markupsafe import escape # For anti Javascript injection purposes
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
import base64
import os
from dotenv import load_dotenv

init_db()

load_dotenv()

app = Flask(__name__)

# Load AES key from .env (16 Bytes for AES-128)
key = os.getenv("ENCRYPTION_KEY")
if not key or len(key.encode()) != 16:
    raise ValueError("Missing or invalid ENCRYPTION_KEY in .env. Must be 16 bytes for AES-128.")

ENCRYPTION_KEY = key.encode()

def pad(text):
    pad_len = 16 - (len(text) % 16)
    return text + chr(pad_len) * pad_len

def unpad(text):
    pad_len = ord(text[-1])
    return text[:-pad_len]

def encrypt_data(data):
    iv = get_random_bytes(16)
    cipher = AES.new(ENCRYPTION_KEY, AES.MODE_CBC, iv)
    padded = pad(data)
    encrypted = cipher.encrypt(padded.encode('utf-8'))
    return base64.b64encode(iv + encrypted).decode('utf-8')

def decrypt_data(enc_data):
    raw = base64.b64decode(enc_data)
    iv = raw[:16]
    ciphertext = raw[16:]
    cipher = AES.new(ENCRYPTION_KEY, AES.MODE_CBC, iv)
    decrypted = cipher.decrypt(ciphertext).decode('utf-8')
    return unpad(decrypted)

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

        #input validation
        if not username or not password or not secret:
            return "All Fields Required."
        
        if len(username) > 20:
            return "Username must be less than 20 characters"
        
        if len(password) < 6:
            return "Password must be more than 6 characters long"
        
        # Secure Bcrypt hashing
        password_hash = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
        encrypted_secret = encrypt_data(secret)
        
        success = insert_user(username, password_hash, encrypted_secret)

        if not success:
            return "Username already exists"
    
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

        #input validation
        if not username or not password:
            return "Both username and password required"
        
        result = get_user(username)

        if result:
            db_password, encrypted_secret = result
            
            if bcrypt.checkpw(password.encode(), db_password):
        # Password verification
                safe_username = escape(username)
                safe_secret = escape(decrypt_data(encrypted_secret))
                return render_template_string(f"""
                <h2>Welcome, {safe_username}!</h2>
                <p>Your secret: {safe_secret}</p>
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
