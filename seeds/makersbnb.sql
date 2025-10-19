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
    bedrooms INT DEFAULT 1,
    bathrooms INT DEFAULT 1,
    max_guests INT DEFAULT 2,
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


INSERT INTO properties (name, price_per_night, description, location, image_url, bedrooms, bathrooms, max_guests, user_id) VALUES
('Cosy cottage', 85.00, 'Nestled in the heart of Margate, this charming and cosy cottage offers the perfect retreat for a relaxing getaway. Just a short stroll from the beach, vibrant shops, and local attractions, the cottage features a welcoming living space, a fully equipped kitchen, and a peaceful garden. Ideal for couples or small families, it''s the perfect blend of comfort and convenience for your seaside escape.', 'Margate', '201.jpeg', 2, 1, 4, 1),
('Extravagant mansion', 450.00, 'Experience luxury like never before in this extravagant mansion in the heart of London. Boasting opulent interiors, grand living spaces, and state-of-the-art amenities, this stunning property offers an unforgettable stay. With elegant bedrooms, a private garden, and impressive entertaining areas, it''s the perfect choice for those seeking sophistication and exclusivity in one of the world''s most vibrant cities.', 'London', '202.jpeg', 5, 4, 10, 2),
('Deluxe hotel', 280.00, 'Indulge in unparalleled luxury at this deluxe hotel in the heart of New York City. With stylish, spacious rooms and world-class amenities, it offers the perfect blend of comfort and sophistication. Located just steps from iconic landmarks, premier shopping, and vibrant dining, this hotel promises an unforgettable experience with exceptional service and stunning views of the city skyline.', 'New York', '203.jpeg', 1, 1, 2, 3);
-- New property for a better homepage layout
INSERT INTO properties (name, price_per_night, description, location, image_url, bedrooms, bathrooms, max_guests, user_id) VALUES
('Modern City Apartment', 95.00, 'A bright and modern 2-bedroom apartment in central Manchester. Close to shops and transport.', 'Manchester', '203.jpeg', 2, 1, 4, 1);

INSERT INTO availabilities (start_date, end_date, property_id) VALUES
('2025-04-01', '2025-04-10', 1),
('2025-05-01', '2025-05-10', 2),
('2025-06-01', '2025-06-10', 3);


INSERT INTO bookings (start_date, end_date, status, property_id, user_id) VALUES
('2025-04-02', '2025-04-09', 'confirmed', 1, 3),
('2025-05-05', '2025-05-09', 'pending', 2, 1),
('2025-06-02', '2025-06-09', 'declined', 3, 2);
