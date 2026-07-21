-- 1. Create and Populate Users Table
CREATE TABLE Users (
    UserID INT PRIMARY KEY,
    UserName VARCHAR(50),
    City VARCHAR(50),
    AccountType VARCHAR(20) -- 'Regular' or 'Premium'
);

INSERT INTO Users (UserID, UserName, City, AccountType) VALUES 
(1, 'Aman Verma', 'Delhi', 'Premium'),
(2, 'Riya Sen', 'Mumbai', 'Regular'),
(3, 'Vikram Singh', 'Bangalore', 'Premium'),
(4, 'Neha Sharma', 'Delhi', 'Regular'),
(5, 'Rahul Dravid', 'Bangalore', 'Premium'),
(6, 'Priya Patel', 'Ahmedabad', 'Regular'),
(7, 'Amit Kumar', 'Pune', 'Premium'),
(8, 'Kavita Reddy', 'Hyderabad', 'Regular'),
(9, 'Suresh Raina', 'Chennai', 'Premium'),
(10, 'Anjali Desai', 'Mumbai', 'Regular'),
(11, 'Rohan Gupta', 'Delhi', 'Premium'),
(12, 'Meera Iyer', 'Chennai', 'Regular'),
(13, 'Karan Johar', 'Mumbai', 'Premium'),
(14, 'Sneha Kapoor', 'Delhi', 'Regular'),
(15, 'Arjun Nair', 'Kochi', 'Premium');


-- 2. Create and Populate Restaurants Table
CREATE TABLE Restaurants (
    RestaurantID INT PRIMARY KEY,
    RestaurantName VARCHAR(100),
    Cuisine VARCHAR(50),
    Rating DECIMAL(2,1)
);

INSERT INTO Restaurants (RestaurantID, RestaurantName, Cuisine, Rating) VALUES 
(101, 'Spice Symphony', 'North Indian', 4.5),
(102, 'Pizza Express', 'Italian', 3.9),
(103, 'Dragon Wok', 'Chinese', 4.2),
(104, 'Taco Fiesta', 'Mexican', 3.8),
(105, 'Burger Joint', 'Fast Food', 4.1),
(106, 'South Indian Delight', 'South Indian', 4.6),
(107, 'Sushi Master', 'Japanese', 4.8),
(108, 'Delhi Darbar', 'North Indian', 4.3),
(109, 'Pasta Bella', 'Italian', 4.0),
(110, 'Curry House', 'North Indian', 3.5),
(111, 'Waffle Street', 'Desserts', 4.7),
(112, 'Vegan Vibes', 'Healthy', 4.4),
(113, 'Bbq Nation', 'BBQ', 4.5),
(114, 'Noodle Bar', 'Chinese', 3.7),
(115, 'Dosa Plaza', 'South Indian', 4.2);


-- 3. Create and Populate Orders Table
CREATE TABLE Orders (
    OrderID INT PRIMARY KEY,
    UserID INT,
    RestaurantID INT,
    BillAmount DECIMAL(10,2),
    OrderDate DATE,
    FOREIGN KEY (UserID) REFERENCES Users (UserID),
    FOREIGN KEY (RestaurantID) REFERENCES Restaurants (RestaurantID)
);

INSERT INTO Orders (OrderID, UserID, RestaurantID, BillAmount, OrderDate) VALUES 
(501, 1, 101, 1200.00, '2026-07-15'),
(502, 2, 102, 450.00, '2026-07-16'),
(503, 3, 105, 350.00, '2026-07-16'),
(504, 4, 108, 1500.00, '2026-07-17'),
(505, 1, 103, 850.00, '2026-07-17'),
(506, 5, 106, 420.00, '2026-07-18'),
(507, 11, 110, 5600.00, '2026-07-18'),
(508, 2, 109, 900.00, '2026-07-18'),
(509, 7, 111, 250.00, '2026-07-19'),
(510, 8, 104, 720.00, '2026-07-19'),
(511, 9, 115, 310.00, '2026-07-19'),
(512, 14, 108, 480.00, '2026-07-20'),
(513, 10, 112, 1100.00, '2026-07-20'),
(514, 3, 107, 2400.00, '2026-07-20'),
(515, 1, 101, 800.00, '2026-07-20');


-- 4. Create and Populate Deliveries Table
CREATE TABLE Deliveries (
    DeliveryID INT PRIMARY KEY,
    OrderID INT,
    DeliveryStatus VARCHAR(20), -- 'Delivered', 'Cancelled', 'In-Transit'
    DeliveryTimeMinutes INT,
    FOREIGN KEY (OrderID) REFERENCES Orders (OrderID)
);


INSERT INTO Deliveries (DeliveryID, OrderID, DeliveryStatus, DeliveryTimeMinutes) VALUES 
(901, 501, 'Delivered', 25),
(902, 502, 'Delivered', 42),
(903, 503, 'Delivered', 18),
(904, 504, 'Delivered', 45),
(905, 505, 'Cancelled', NULL),
(906, 506, 'Delivered', 22),
(907, 507, 'Delivered', 38),
(908, 508, 'In-Transit', 15),
(909, 509, 'Delivered', 12),
(910, 510, 'Cancelled', NULL),
(911, 511, 'Delivered', 29),
(912, 512, 'Delivered', 31),
(913, 513, 'In-Transit', 5),
(914, 514, 'Delivered', 55),
(915, 515, 'Cancelled', 10);


--SECTION A:
-- Q1:
SELECT u.UserName, r.RestaurantName, o.BillAmount from Users u, Restaurants r, Orders o WHERE u.UserID = o.UserID AND r.RestaurantID = o.RestaurantID

--Q2:
SELECT DISTINCT r.RestaurantName FROM Restaurants r JOIN Orders o ON r.RestaurantID = o.RestaurantID JOIN Deliveries d ON o.OrderID = d.OrderID;

--Q3:
SELECT o.OrderID, u.UserName FROM Orders oJOIN Users u ON o.UserID = u.UserIDJOIN Deliveries d ON o.OrderID = d.OrderIDWHERE d.DeliveryTimeMinutes > 35;


--Q4:
SELECT u.UserName, SUM(o.BillAmount) AS TotalSpent FROM Users u JOIN Orders o ON u.UserID = o.UserID GROUP BY u.UserName;


--SECTION B:
--Q5:
SELECT u.UserName, COUNT(o.OrderID) AS TotalOrders FROM Users u JOIN Orders o ON u.UserID = o.UserID GROUP BY u.UserName;

--Q6:
SELECT r.RestaurantName FROM Restaurants r JOIN Orders o ON r.RestaurantID = o.RestaurantID JOIN Users u ON o.UserID = u.UserID WHERE u.City = 'Delhi' GROUP BY r.RestaurantID, r.RestaurantName HAVING SUM(o.BillAmount) > 5000;

--Q7:
SELECT r.RestaurantName, COUNT(d.DeliveryID) AS CancelledOrderCount FROM Restaurants r JOIN Orders o ON r.RestaurantID = o.RestaurantID JOIN Deliveries d ON o.OrderID = d.OrderID WHERE d.DeliveryStatus = 'Cancelled' GROUP BY r.RestaurantID, r.RestaurantName;


--SECTION C:
--Q8:
SELECT DISTINCT  u.UserName,  u.City FROM Users u JOIN Orders o ON u.UserID = o.UserID WHERE o.BillAmount > (SELECT AVG(BillAmount) FROM Orders);

--Q9:
SELECT r.Cuisine, AVG(d.DeliveryTimeMinutes) AS AvgDeliveryTime FROM Restaurants r JOIN Orders o ON r.RestaurantID = o.RestaurantID JOIN Deliveries d ON o.OrderID = d.OrderID WHERE r.Rating > 4.0 GROUP BY r.Cuisine;


--SECTION D:
--Q10:
SELECT r.Cuisine,  r.RestaurantName, COUNT(o.OrderID) AS OrderCount, RANK() OVER (PARTITION BY r.Cuisine ORDER BY COUNT(o.OrderID) DESC) AS Rank FROM Restaurants r JOIN Orders o ON r.RestaurantID = o.RestaurantID GROUP BY r.Cuisine, r.RestaurantID, r.RestaurantName;