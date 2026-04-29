# Home Services Booking System

## Overview

The Home Services Booking System is a platform designed to connect users with service providers for various home-related tasks such as cleaning, repairs, and maintenance. Users can browse, book, and manage home services, while providers can list their services and manage appointments.

## Features

### For Users 

* Browse Services: Discover various home services offered by providers.
* Search and Filter: Find services based on location, type, and ratings.
* Booking: Schedule and book appointments with service providers.
* Provider Profiles: View detailed profiles including ratings and reviews.
* Appointment Management: Track and manage your bookings.
* Reviews: Leave and read feedback about service providers.

### For Service Providers

* Profile Management: Create and manage your service provider profile.
* Service Listings: Add, update, or remove services you offer.
* Booking Management: Manage your appointments and bookings.
* Review Management: Respond to user reviews and feedback.

### For Admins

* User Management: Manage user and provider accounts, including registration and deactivation.
* Service Approval: Review and approve service listings.
* Reporting: Access reports on service usage, user activity, and provider performance.



## How to Run our website

### Prerequisites 

* Python (version 3.6 or higher)
* Django (version 3.2 or higher)
* PostgreSQL or any other supported database

### Steps to follow : 

1. Clone the Repository

```
git clone https://github.com/Mahaning/Home_Service_Django_Project.git
cd Home_Service_Django_Project
```

2. Create a Virtual Environment

```
python -m venv venv
```

3. Activate the Virtual Environment

* On Windows:

```
venv\S cripts\a ctivate
```

* On macOS/Linux:

```
source venv/bin/activate
```

4. Install Dependencies

```
pip install -r requirements.txt
```

5. Apply Migrations

```
python manage.py migrate
```

6. Create a Superuser (for Admin Access)

```
python manage.py createsuperuser
```

7. Run the Application

```
python manage.py runserver
```

The application will be available at `http://localhost:8000`.

## Usage

* User Access: Sign up or log in to browse services and book appointments.
* Service Provider Access: Register to list services and manage bookings.
* Admin Access: Log in to manage users, providers, and services.
