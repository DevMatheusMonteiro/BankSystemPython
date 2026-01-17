CREATE TABLE IF NOT EXISTS individual_person (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    monthly_income REAL, -- renda mensal
    age INTEGER,
    full_name TEXT,
    mobile_phone TEXT,
    email TEXT,
    category TEXT,
    balance REAL -- balance
);

CREATE TABLE IF NOT EXISTS legal_entity (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    revenue REAL, -- faturamento
    age INTEGER,
    trade_name TEXT, -- nome fantasia
    mobile_phone TEXT,
    corporate_email TEXT,
    category TEXT,
    balance REAL -- saldo
);


INSERT INTO individual_person (monthly_income, age, full_name, mobile_phone, email, category, balance)
VALUES
(5000.00, 35, 'João da Silva', '9999-8888', 'joao@example.com', 'Categoria A', 10000.00),
(4000.00, 45, 'Maria Oliveira', '7777-6666', 'maria@example.com', 'Categoria B', 15000.00),
(6000.00, 28, 'Pedro Santos', '5555-4444', 'pedro@example.com', 'Categoria C', 8000.00);

INSERT INTO legal_entity (revenue, age, trade_name, mobile_phone, corporate_email, category, balance)
VALUES
(100000.00, 10, 'Empresa XYZ', '1111-2222', 'contato@empresa.com', 'Categoria A', 50000.00),
(80000.00, 5, 'Empresa ABC', '3333-4444', 'contato@abc.com', 'Categoria B', 70000.00),
(120000.00, 8, 'Empresa 123', '5555-6666', 'contato@123.com', 'Categoria C', 90000.00);
