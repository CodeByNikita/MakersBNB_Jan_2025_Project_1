table: users
id: serial
username: text
email: text 
phone_number: text

table: properties
id: serial
user_id: foreign key
name: text
price: float
description: text
location: text

table: availabilities
id: serial
property_id: foreign key
start_date: date
end_date: date

table: bookings
id: serial
property_id: foreign key
start_date: date
end_date: date
user_id: foreign key
status: text (pending, declined, accepted)