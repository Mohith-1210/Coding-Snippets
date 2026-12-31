-- Week-05 Create Table for users with constraints

CREATE TABLE(
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    email TEXT NOT NULL UNIQUE,
        CONSTRAINT email_lowercase CHECK (email = LOWER(email))
        CONSTRAINT email_non_empty CHECK (CHAR_LENGTH(TRIM(email)) > 0)
    password_hash NOT NULL 
        CONSTRAINT password_not_null CHECK (CHAR_LENGTH(password_hash) > 0)
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);