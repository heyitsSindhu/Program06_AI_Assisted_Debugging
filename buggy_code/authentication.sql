-- Intentionally insecure: plaintext password storage and unsafe query concatenation.
CREATE TABLE users_demo(id INTEGER PRIMARY KEY, username TEXT, password TEXT);
-- SELECT * FROM users WHERE username=' + username + ' AND password=' + password;
SELECT id, username, password FROM users_demo;
