-- Store a strong password hash (Argon2id/bcrypt/scrypt), never a plaintext password.
CREATE TABLE users(id INTEGER PRIMARY KEY, username VARCHAR(100) NOT NULL UNIQUE, password_hash VARCHAR(255) NOT NULL);
-- Application query must be parameterized, e.g. SELECT id, username FROM users WHERE username = ?;
-- Verify password against hash in application code. Never return password_hash to clients.
-- Use secure random sessions; rotate after login; set Secure, HttpOnly, SameSite cookies.
