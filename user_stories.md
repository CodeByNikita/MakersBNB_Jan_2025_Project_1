## Headline specifications

> Any signed-up user can list a new space.

As a user
When I sign up for an account
I can log in and access more features

As a user
When I am logged in
I can list a space for rent on the website

> Users can list multiple spaces.

As a user
I should be able to add any number of spaces I have available

> Users should be able to name their space, provide a short description of the space, and a price per night.

As a user
When I am creating my listing
I can add a name, a description, and a price per night, and an address.

> Users should be able to offer a range of dates where their space is available.

As a user
When I am creating a listing (or after I have created one) I should be able to add dates when it is available or unavailable

> Any signed-up user can request to hire any space for one night, and this should be approved by the user that owns that space.

As a user
when I am signed-in
I can request to hire a space for a minimum of one night

As a user
When I am hosting a space
I should be able to view bookings and approve it if the dates are available

> Nights for which a space has already been booked should not be available for users to book that space.

As a user
When a space is booked by another user
I cannot book it out

> Until a user has confirmed a booking request, that space can still be booked for that night.

As a user hosting a space
when another user is booking a space
it should remain available until they have completed the booking process

## Nice-to-haves

Users should receive an email whenever one of the following happens:
- They sign up
- They create a space
- They update a space
- A user requests to book their space                                         
- They confirm a request
- They request to book a space
- Their request to book a space is confirmed
- Their request to book a space is denied
Users should receive a text message to a provided number whenever one of the following happens:
- A user requests to book their space
- Their request to book a space is confirmed
- Their request to book a space is denied
- A ‘chat’ functionality once a space has been booked, allowing users whose space-booking request has been confirmed to chat with the user that owns that space
- Basic payment implementation though Stripe.