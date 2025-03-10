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
