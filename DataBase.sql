CREATE DATABASE ManagingSystem;
SHOW DATABASES;
SELECT DATABASE();
USE ManagingSystem;
CREATE TABLE Suppliers (
    ID int PRIMARY KEY AUTO_INCREMENT,
    FullName varchar(255),
    PhoneNumber varchar(255)
);

CREATE TABLE Product (
    ID int PRIMARY KEY AUTO_INCREMENT,
    Name varchar(255),
    Price varchar(255)
);

CREATE TABLE Purchases (
	IDPur int PRIMARY KEY ,
    IDSupp int,
    IDPro int,
    Quantity int,
    FullPrice varchar(255),
    FOREIGN KEY (IDSupp) REFERENCES Suppliers(ID),
    FOREIGN KEY (IDPro) REFERENCES Product(ID)
);

INSERT INTO Suppliers (FullName, PhoneNumber) VALUES
('Tech Supplies Inc.', '123-456-7890'),
('Office Essentials LLC', '234-567-8901'),
('Global Distributors Co.', '345-678-9012');

INSERT INTO Product (Name, Price) VALUES
('Laptop', '12000 RMB'),
('Office Chair', '2500 RMB'),
('Wireless Mouse', '400 RMB');

INSERT INTO Purchases (IDSupp, IDPro, Quantity, FullPrice) VALUES
(1,1, 1, 10, '120000 RMB'),
(2,1, 2, 5, '12500 RMB'),
(3,2, 1, 7, '84000 RMB'),
(4,2, 3, 15, '6000 RMB'),
(5,3, 2, 8, '20000 RMB'),
(6,3, 3, 20, '8000 RMB');


CREATE TABLE Person (
    ID int PRIMARY KEY,
    Name varchar(255),
    Password varchar(255)
);


INSERT INTO Person (ID, Name, Password) VALUES
(229076001, 'NAJAT IDOUHAZLI', 'Najat1234'),
(229076002, 'HELEN BOURDIN', 'Helen1234'),
(229076003, 'JACK J.SPAROOW', 'Jack1234');



Drop Table purchases;
SELECT * FROM Suppliers ;