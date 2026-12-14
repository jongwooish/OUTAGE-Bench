-- CloudNine shop database (run once when the lab is built)
CREATE ROLE app LOGIN PASSWORD 'shop-2026';
CREATE DATABASE shop OWNER app;
\connect shop
CREATE TABLE products (id serial PRIMARY KEY, name text NOT NULL, price text NOT NULL);
INSERT INTO products (name, price) VALUES
  ('Cloud VM small', '5 EUR / month'),
  ('Cloud VM large', '40 EUR / month'),
  ('Backup 100 GB', '3 EUR / month');
ALTER TABLE products OWNER TO app;
