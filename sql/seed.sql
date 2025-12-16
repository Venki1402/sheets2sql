-- sql/seed.sql

INSERT INTO departments (name) VALUES 
('Computer Science'),
('Math'),
('Physics'),
('Chemistry')
ON CONFLICT (name) DO NOTHING;