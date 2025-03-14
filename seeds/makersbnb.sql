DROP TABLE IF EXISTS bookings;
DROP TABLE IF EXISTS availabilities;
DROP TABLE IF EXISTS properties;
DROP TABLE IF EXISTS users;

CREATE TABLE users (
    id INT GENERATED ALWAYS AS IDENTITY,
    PRIMARY KEY(id),
    username text,
    email text,
    phone_number text,
    password text
);

CREATE TABLE properties (
    id INT GENERATED ALWAYS AS IDENTITY,
    PRIMARY KEY(id),
    name text,
    price_per_night float,
    description text,
    location text,
    image_url text,
    user_id INT,
    constraint fk_user
        foreign key(user_id)
            references users(id)
                on delete cascade
);

CREATE TABLE availabilities (
    id INT GENERATED ALWAYS AS IDENTITY,
    PRIMARY KEY(id),
    start_date date,
    end_date date,
    property_id INT,
    constraint fk_property
        foreign key(property_id)
            references properties(id)
                on delete cascade
);

CREATE TABLE bookings (
    id INT GENERATED ALWAYS AS IDENTITY,
    PRIMARY KEY(id),
    start_date DATE,
    end_date DATE,
    status TEXT,
    property_id INT,
    constraint fk_property
        foreign key(property_id)
            references properties(id)
                on delete cascade,
    user_id INT,
    constraint fk_user
        foreign key(user_id)
            references users(id)
                on delete cascade
);


INSERT INTO users (username, email, phone_number, password) VALUES
('user_one', 'user_one@example.com', '07123456789', 'password111'),
('user_two', 'user_two@example.com', '07987654321', 'password222'),
('user_three', 'user_three@example.com', '07891243567', 'password333');


INSERT INTO properties (name, price_per_night, description, location, image_url, user_id) VALUES
('Cosy cottage', 100.00, 'Fantastic place', 'Margate', '201.jpeg', 1),
('Extravagant mansion', 200.00, 'Really Fantastic place', 'London', '202.jpeg', 2),
('Deluxe hotel', 300.00, 'Really really Fantastic place', 'New York', '203.jpeg', 3);


INSERT INTO availabilities (start_date, end_date, property_id) VALUES
('2025-04-01', '2025-04-10', 1),
('2025-05-01', '2025-05-10', 2),
('2025-06-01', '2025-06-10', 3);


INSERT INTO bookings (start_date, end_date, status, property_id, user_id) VALUES
('2025-04-02', '2025-04-09', 'confirmed', 1, 3),
('2025-05-05', '2025-05-09', 'pending', 2, 1),
('2025-06-02', '2025-06-09', 'declined', 3, 2);
