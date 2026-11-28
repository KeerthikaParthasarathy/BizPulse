# BizPulse – Business Intelligence & Sales Analytics Platform

BizPulse is a business intelligence MVP for exploring sales performance. It combines a Django REST API with a Next.js dashboard to present revenue, profit, order, and monthly sales metrics for a selected date range.

## Week 1 MVP status

The current MVP includes:

- JWT login and authenticated API requests.
- A working Next.js dashboard with KPI cards and Recharts visualizations.
- Sales analytics for revenue, cost, gross profit, profit margin, order count, and average order value.
- Monthly revenue and profit analytics.
- Preset date filters for the last 7, 30, and 90 days, all time, and a custom date range.
- Django REST endpoints for registration, business creation, product creation, and sales analytics.
- A synthetic demo dataset for development.

The dashboard currently uses business ID `1`. Other sidebar sections are placeholders, and customer/order management screens and revenue prediction are planned rather than implemented.

## Technology stack

**Backend:** Python, Django, Django REST Framework, Simple JWT<br>
**Database:** PostgreSQL<br>
**Frontend:** Next.js, React, TypeScript, Tailwind CSS, Recharts<br>
**Dataset generation:** Faker, NumPy, Pandas

## Implemented features

- User registration with password validation and JWT authentication.
- Business creation with an owner membership.
- Product creation for business owners and admins.
- Sales analytics for delivered orders with inclusive date filtering.
- Monthly sales aggregation for delivered orders.
- Dashboard charts, KPIs, and summary insights.
- Synthetic business data generation for local analytics development.

## Planned features

- Working navigation and dedicated Sales Analytics, Products, Customers, Orders, and Settings pages.
- Customer and order management APIs and user interfaces.
- Business selection instead of the dashboard's current fixed business ID.
- Expanded product management, including listing and editing products.
- Revenue prediction and forecasting.

## API endpoints

Backend base URL: `http://127.0.0.1:8000/`<br>
Protected endpoints require `Authorization: Bearer <access_token>`.

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/api/businesses/register/` | Register a user |
| `POST` | `/api/auth/token/` | Obtain JWT access and refresh tokens |
| `POST` | `/api/auth/token/refresh/` | Refresh an access token |
| `POST` | `/api/businesses/create/` | Create a business and owner membership |
| `POST` | `/api/businesses/{business_id}/products/create/` | Create a product (owner/admin) |
| `GET` | `/api/businesses/{business_id}/analytics/sales/` | Retrieve sales KPIs |
| `GET` | `/api/businesses/{business_id}/analytics/monthly-sales/` | Retrieve monthly revenue and profit |

Both analytics endpoints accept optional `start_date` and `end_date` query parameters in `YYYY-MM-DD` format. For example:

```text
/api/businesses/1/analytics/sales/?start_date=2026-10-29&end_date=2026-11-28
```

Analytics endpoints return data for delivered orders and require active membership in the requested business.

## Data model

The Django `businesses` app defines `Business`, `BusinessMembership`, `Product`, `Customer`, `Order`, and `OrderItem` models. Memberships connect users to businesses and assign roles. Products, customers, and orders belong to a business; orders contain order items with quantity and unit price/cost snapshots.

## Demo dataset

The documented demo dataset contains synthetic records generated with Faker:

| Record type | Count |
|---|---:|
| Products | 30 |
| Customers | 500 |
| Orders | 5,000 |
| Order items | 10,004 |

These figures describe the demo dataset snapshot; generated item totals can vary when the dataset is regenerated.

## Getting started

### 1. Clone the repository

```bash
git clone https://github.com/KeerthikaParthasarathy/BizPulse.git
cd BizPulse
```

### 2. Configure and start the backend

Create and activate a virtual environment from the `backend` directory.

**Windows PowerShell:**

```powershell
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Windows Command Prompt:**

```bat
cd backend
python -m venv venv
venv\Scripts\activate.bat
```

Install backend dependencies and create a local environment file from the example:

```bash
pip install -r requirements.txt
```

```powershell
# PowerShell, from the backend directory
Copy-Item .env.example .env
```

Edit `backend/.env` with your local PostgreSQL credentials and a private Django secret key. The example contains placeholders only. Do not commit `.env` or share its secret values.

Apply migrations and start Django:

```bash
python manage.py migrate
python manage.py runserver
```

The API is available at `http://127.0.0.1:8000/`.

### 3. Start the frontend

In a separate terminal, install dependencies and start the Next.js development server:

```bash
cd frontend
npm install
npm run dev
```

Open `http://localhost:3000`. The frontend currently calls the backend at `http://127.0.0.1:8000`; run both applications locally at those addresses for the default setup.

## Project structure

```text
BizPulse/
├── backend/
│   ├── apps/businesses/
│   │   ├── migrations/
│   │   ├── services/analytics.py
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── urls.py
│   │   └── views.py
│   ├── config/
│   ├── .env.example
│   ├── manage.py
│   └── requirements.txt
├── datasets/
│   └── generators/generate_dataset.py
├── frontend/
│   ├── app/
│   │   ├── api.ts
│   │   └── page.tsx
│   └── package.json
└── README.md
```
