# BizPulse

### AI-Powered Business Intelligence & Revenue Prediction Platform

**Turn Business Data Into Better Decisions.**

BizPulse is a business intelligence platform designed to help small and medium-sized businesses understand their sales performance, monitor revenue, calculate profits, and make data-driven decisions.

The platform uses business transaction data to generate meaningful analytics and insights through REST APIs.

## Project Objectives

- Track business sales and transactions.
- Monitor revenue, costs, and gross profit.
- Calculate profit margins and average order value.
- Analyse sales within custom date ranges.
- Generate business insights from transaction data.

## Current Development Status

**Phase 1 – Backend MVP: Completed**

- Django REST API
- PostgreSQL database
- JWT authentication
- Business and product management
- Transaction dataset generation
- Sales analytics and date filtering
- API testing using Postman

## Technology Stack

### Backend
- Python
- Django
- Django REST Framework
- Django Simple JWT

### Database
- PostgreSQL

### Data Processing
- Pandas
- NumPy
- Faker (synthetic dataset generation)

### API Testing
- Postman

### Development Tools
- Visual Studio Code
- Git and GitHub


## Core Features

### 1. User Authentication
- User registration
- Secure password hashing
- JWT-based authentication

### 2. Business Management
- Create business profiles
- Assign business ownership
- Manage business membership and roles

### 3. Product Management
- Add products to a business
- Store selling prices and cost prices
- Calculate profit per unit
- Track product stock quantities

### 4. Transaction Management
- Manage customer records
- Generate customer orders
- Maintain order items and quantities
- Track order and payment statuses

### 5. Sales Analytics
- Calculate total revenue
- Calculate total cost
- Calculate gross profit
- Calculate profit margin
- Calculate average order value
- Filter analytics using custom date ranges

## API Endpoints

Base URL:

`http://127.0.0.1:8000/`

### Authentication

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/businesses/register/` | Register a new user |
| POST | `/api/auth/token/` | Generate JWT tokens |
| POST | `/api/auth/token/refresh/` | Refresh access token |

### Business Management

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/businesses/create/` | Create a business |

### Product Management

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/businesses/{business_id}/products/create/` | Add a product to a business |

### Sales Analytics

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/businesses/{business_id}/analytics/sales/` | Retrieve sales analytics |

Optional query parameters:

- `start_date` – Filter analytics from a specific date.
- `end_date` – Filter analytics up to a specific date.

Example:

`/api/businesses/1/analytics/sales/?start_date=2026-10-29&end_date=2026-11-28`

## Database Structure

BizPulse uses PostgreSQL to store business and transaction data.

### Main Database Models

| Model | Purpose |
|---|---|
| Business | Stores business information |
| BusinessMembership | Connects users with businesses and roles |
| Product | Stores product details, prices and stock |
| Customer | Stores customer information |
| Order | Stores customer orders and their statuses |
| OrderItem | Stores products, quantities, costs and selling prices for each order |

### Generated Demo Dataset

The current demo database contains:

| Data | Records |
|---|---:|
| Products | 30 |
| Customers | 500 |
| Orders | 5,000 |
| Order Items | 10,004 |

The dataset uses synthetic data generated with Faker for development and analytics testing.

## Installation and Setup

Follow these steps to run the BizPulse backend locally.

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd BizPulse
```

### 2. Create a Virtual Environment

```bash
cd backend
python -m venv venv
```

### 3. Activate the Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file inside the backend folder.

Add your own PostgreSQL database settings:

```env
SECRET_KEY=your_django_secret_key
DEBUG=True
DB_NAME=bizpulse_db
DB_USER=postgres
DB_PASSWORD=your_database_password
DB_HOST=localhost
DB_PORT=5432
```

**Important:** Never upload your actual `.env` file or database password to GitHub.

### 6. Apply Database Migrations

```bash
python manage.py migrate
```

### 7. Start the Development Server

```bash
python manage.py runserver
```

The backend will be available at:

`http://127.0.0.1:8000/`

## Project Structure

```text
BizPulse/
│
├── backend/
│   ├── apps/
│   │   └── businesses/
│   │       ├── migrations/
│   │       ├── services/
│   │       │   └── analytics.py
│   │       ├── models.py
│   │       ├── serializers.py
│   │       ├── views.py
│   │       └── urls.py
│   │
│   ├── config/
│   ├── core/
│   ├── .env
│   ├── manage.py
│   └── requirements.txt
│
├── datasets/
│   ├── generators/
│   │   └── generate_dataset.py
│   └── sample_data/
│
├── docs/
├── frontend/
└── README.md
```