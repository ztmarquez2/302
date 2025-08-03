SecureApp

This project is a secure Flask-based web application that demonstrates authentication, encryption, and secure coding practices. It started as a vulnerable app and was gradually hardened against common threats like weak password storage, data leakage, and SQL injection. The final result is a practical example of how to build defensible applications from the ground up.

Features

- User registration and login with input validation
- AES-CBC encryption for user secrets
- Password hashing with bcrypt
- Safe storage and retrieval of credentials in an SQLite database
- Escape handling to prevent stored cross-site scripting (XSS)
- Protection against SQL injection using parameterized queries
- Environment-based AES key management

Libraries Used

- Flask (Python web framework)
- PyCryptodome (for AES encryption)
- Bcrypt (for password hashing)
- SQLite3 (as the embedded database)
- python-dotenv (to load secrets from `.env`)

Project Structure

```
SecureApp/
├── app/
│   ├── __init__.py
│   ├── routes.py
│   ├── crypto_utils.py
│   ├── DatabaseHandler.py
│   └── templates/
│       ├── index.html
│       ├── login.html
│       └── register.html
├── .env
├── main.py
├── requirements.txt
├── README.md
└── users.db
```

Setup Instructions

1. Clone the repo  
2. Create a `.env` file in the root directory with the following:

   ```
   ENCRYPTION_KEY=MySixteenByteKey
   ```

   Make sure your key is exactly 16 bytes.

3. Install dependencies:

   ```
   pip install -r requirements.txt
   ```

4. Run the app:

   ```
   python main.py
   ```

5. Visit `http://localhost:5000` in your browser

Notes

This app was intentionally built from a vulnerable state to demonstrate real-world hardening techniques. Each improvement has been documented and explained in the final report. This project shows how to take a weak system and progressively secure it using modern best practices.
