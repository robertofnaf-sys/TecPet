CREATE DATABASE IF NOT EXISTS TECPET;
USE TECPET;

CREATE TABLE IF NOT EXISTS roles (
    role_id INT AUTO_INCREMENT PRIMARY KEY,
    role_name VARCHAR(50) NOT NULL,
    is_active TINYINT(1) DEFAULT 1
) ENGINE=InnoDB;
	
CREATE TABLE IF NOT EXISTS users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    role_id INT,
    is_active TINYINT(1) DEFAULT 1,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (role_id) REFERENCES roles(role_id)
) ENGINE=InnoDB;
	
ALTER TABLE users ADD COLUMN correo VARCHAR(100);
ALTER TABLE users ADD COLUMN salario DECIMAL(10,2);

CREATE TABLE IF NOT EXISTS cash_sessions (
    session_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    opening_time DATETIME DEFAULT CURRENT_TIMESTAMP,
    closing_time DATETIME NULL,
    opening_balance DECIMAL(10,2) NOT NULL,
    expected_balance DECIMAL(10,2) NULL,
    actual_balance DECIMAL(10,2) NULL,
    status VARCHAR(20) DEFAULT 'Abierta',
    FOREIGN KEY (user_id) REFERENCES users(user_id)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS categories (
    category_id INT AUTO_INCREMENT PRIMARY KEY,
    category_name VARCHAR(100) NOT NULL UNIQUE,
    is_active TINYINT(1) DEFAULT 1
) ENGINE=InnoDB;

USE TECPET;

CREATE TABLE IF NOT EXISTS clientes (
    cliente_id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(150) NOT NULL,
    telefono VARCHAR(20),
    correo VARCHAR(100),
    compras INT DEFAULT 0,
    is_active TINYINT(1) DEFAULT 1
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS mascotas (
    mascota_id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    tipo VARCHAR(100),
    cliente_id INT,
    is_active TINYINT(1) DEFAULT 1,
    FOREIGN KEY (cliente_id) REFERENCES clientes(cliente_id)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS  suppliers (
    supplier_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(150) NOT NULL,
    phone VARCHAR(20),
    email VARCHAR(100),
    is_active TINYINT(1) DEFAULT 1
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS products (
    product_id INT AUTO_INCREMENT PRIMARY KEY,
    barcode VARCHAR(100) NOT NULL UNIQUE,
    product_name VARCHAR(255) NOT NULL,
    category_id INT,
    supplier_id INT,
    cost_price DECIMAL(10,2) NOT NULL,
    sale_price DECIMAL(10,2) NOT NULL,
    tax_percentage DECIMAL(5,2) DEFAULT 0.00,
    current_stock INT DEFAULT 0,
    min_stock INT DEFAULT 3,
    is_active TINYINT(1) DEFAULT 1,
    FOREIGN KEY (category_id) REFERENCES categories(category_id),
    FOREIGN KEY (supplier_id) REFERENCES suppliers(supplier_id)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS  purchases (
    purchase_id INT AUTO_INCREMENT PRIMARY KEY,
    supplier_id INT,
    user_id INT,
    purchase_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    total_cost DECIMAL(10,2) NOT NULL,
    FOREIGN KEY (supplier_id) REFERENCES suppliers(supplier_id),
    FOREIGN KEY (user_id) REFERENCES users(user_id)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS  purchase_details (
    detail_id INT AUTO_INCREMENT PRIMARY KEY,
    purchase_id INT,
    product_id INT,
    quantity INT NOT NULL,
    unit_cost DECIMAL(10,2) NOT NULL,
    FOREIGN KEY (purchase_id) REFERENCES purchases(purchase_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
) ENGINE=InnoDB;

CREATE TABLE  IF NOT EXISTS sales (
    sale_id INT AUTO_INCREMENT PRIMARY KEY,
    session_id INT NOT NULL,
    user_id INT,
    sale_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    subtotal DECIMAL(10,2) NOT NULL,
    total_tax DECIMAL(10,2) NOT NULL,
    total_amount DECIMAL(10,2) NOT NULL,
    payment_method VARCHAR(50) DEFAULT 'Efectivo',
    FOREIGN KEY (session_id) REFERENCES cash_sessions(session_id),
    FOREIGN KEY (user_id) REFERENCES users(user_id)
) ENGINE=InnoDB;

ALTER TABLE sales ADD COLUMN cliente_id INT;
ALTER TABLE sales ADD FOREIGN KEY (cliente_id) REFERENCES clientes(cliente_id);

INSERT INTO cash_sessions (user_id, opening_balance, status) 
VALUES (1, 1000.00, 'Abierta');

CREATE TABLE IF NOT EXISTS sale_details (
    detail_id INT AUTO_INCREMENT PRIMARY KEY,
    sale_id INT,
    product_id INT,
    quantity INT NOT NULL,
    unit_price DECIMAL(10,2) NOT NULL,
    tax_amount DECIMAL(10,2) NOT NULL,
    FOREIGN KEY (sale_id) REFERENCES sales(sale_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
) ENGINE=InnoDB;

INSERT INTO roles (role_name) 
VALUES ('Administrador'), ('Vendedor');
INSERT INTO users (username, password_hash, role_id)  
VALUES ('admin', 'admin123', 1);
INSERT INTO categories (category_name) 
VALUES ('Alimentos'), ('Accesorios'), ('Higiene y Estética'), ('Juguetes');
INSERT INTO suppliers (name, phone, email) 
VALUES 
('Distribuidora PetMex', '229-123-4567', 'ventas@petmex.com'),
('Accesorios Caninos SA de CV', '229-100-1122', 'contacto@accesorioscaninos.com');
INSERT INTO products (barcode, product_name, category_id, supplier_id, cost_price, sale_price, tax_percentage, current_stock, min_stock)
VALUES 
('7501234567890', 'Bulto Croquetas Perro Adulto 15kg', 1, 1, 800.00, 1150.00, 16.00, 15, 3),
('7509876543210', 'Collar Reflectante Ajustable Talla M', 2, 2, 85.00, 150.00, 16.00, 25, 5),
('7501122334455', 'Shampoo Antipulgas Avena 500ml', 3, 1, 60.00, 120.00, 16.00, 12, 4);

-- TRIGGERS --

-- suma productos al inventario --

DELIMITER $$

CREATE TRIGGER trg_increase_stock_after_purchase
AFTER INSERT ON purchase_details
FOR EACH ROW
BEGIN
    UPDATE products
    SET current_stock = current_stock + NEW.quantity
    WHERE product_id = NEW.product_id;
END$$

DELIMITER ;

-- resta productos cuando hace una venta --

DELIMITER $$

CREATE TRIGGER trg_decrease_stock_after_sale
AFTER INSERT ON sale_details
FOR EACH ROW
BEGIN
    UPDATE products
    SET current_stock = current_stock - NEW.quantity
    WHERE product_id = NEW.product_id;
END$$

DELIMITER ;

-- Evita que vendas si no hay suficiente producto --

DELIMITER $$

CREATE TRIGGER trg_validate_stock_before_sale
BEFORE INSERT ON sale_details
FOR EACH ROW
BEGIN
    DECLARE stock_actual INT;

    SELECT current_stock INTO stock_actual
    FROM products
    WHERE product_id = NEW.product_id;

    IF stock_actual < NEW.quantity THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Error: Stock insuficiente para realizar la venta';
    END IF;
END$$

DELIMITER ;

-- Evitar vender stock si no hay suficiente producto --

DELIMITER $$

CREATE TRIGGER trg_restore_stock_after_delete_sale
AFTER DELETE ON sale_details
FOR EACH ROW
BEGIN
    UPDATE products
    SET current_stock = current_stock + OLD.quantity
    WHERE product_id = OLD.product_id;
END$$

DELIMITER ;

-- index --

-- usuarios --
CREATE INDEX idx_users_role_id ON users(role_id);

-- productos --
CREATE INDEX idx_products_category_id ON products(category_id);
CREATE INDEX idx_products_supplier_id ON products(supplier_id);
CREATE INDEX idx_products_name ON products(product_name);

-- compras --
CREATE INDEX idx_purchases_supplier_id ON purchases(supplier_id);
CREATE INDEX idx_purchases_user_id ON purchases(user_id);
CREATE INDEX idx_purchases_date ON purchases(purchase_date);

-- detalles de la compra--
CREATE INDEX idx_purchase_details_purchase_id ON purchase_details(purchase_id);
CREATE INDEX idx_purchase_details_product_id ON purchase_details(product_id);

-- ventas --
CREATE INDEX idx_sales_session_id ON sales(session_id);
CREATE INDEX idx_sales_user_id ON sales(user_id);
CREATE INDEX idx_sales_date ON sales(sale_date);

-- detalles de las ventas --
CREATE INDEX idx_sale_details_sale_id ON sale_details(sale_id);
CREATE INDEX idx_sale_details_product_id ON sale_details(product_id);


ANALYZE TABLE roles;
ANALYZE TABLE users;
ANALYZE TABLE cash_sessions;
ANALYZE TABLE categories;
ANALYZE TABLE suppliers;
ANALYZE TABLE products;
ANALYZE TABLE purchases;
ANALYZE TABLE purchase_details;
ANALYZE TABLE sales;
ANALYZE TABLE sale_details;

EXPLAIN SELECT * FROM products WHERE product_name = 'Croquetas';