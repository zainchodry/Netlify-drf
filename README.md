# Netflix DRF API

This project is a **Django Rest Framework (DRF)** implementation for a **Netflix-like application** with user authentication, content management, and subscription-based access control.

---

## **Features**

* JWT Authentication (Login, Register)
* Custom User Model (Email as Username)
* Subscription Management (Free & Paid Plans)
* Content Management (Movies, TV Shows, Series)
* Genres & Filtering
* Permissions:

  * Staff users can create, update, delete content
  * Normal users can view content if subscribed
* API Versioning

---

## **Tech Stack**

* Python 3.10+
* Django 4.x
* Django Rest Framework (DRF)
* djangorestframework-simplejwt (for JWT auth)
* PostgreSQL / SQLite (for development)

---

## **Setup Instructions**

### 1. **Clone Repository**

```bash
git clone https://github.com/zainchodry/netflix-drf.git
cd netflix-drf
```

### 2. **Create Virtual Environment**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. **Install Dependencies**

```bash
pip install -r requirements.txt
```

### 4. **Configure Database**

Update **settings.py** for your database (PostgreSQL or SQLite).

### 5. **Run Migrations**

```bash
python manage.py migrate
```

### 6. **Create Superuser**

```bash
python manage.py createsuperuser
```

### 7. **Run Server**

```bash
python manage.py runserver
```

---

## **API Endpoints**

### **Auth**

* **POST** `/api/accounts/register/` – Register new user
* **POST** `/api/accounts/login/` – Login and get JWT tokens

### **Contents**

* **GET** `/api/contents/` – List all contents (Movies, Series)
* **POST** `/api/contents/` – Create new content (Staff only)
* **GET** `/api/contents/<id>/` – Retrieve content details
* **PUT/PATCH** `/api/contents/<id>/` – Update content (Staff only)
* **DELETE** `/api/contents/<id>/` – Delete content (Staff only)

### **Genres**

* **GET** `/api/genres/` – List all genres
* **POST** `/api/genres/` – Add new genre (Staff only)

---

## **Testing with cURL**

### Register User

```bash
curl -X POST http://127.0.0.1:8000/api/accounts/register/ \
-H 'Content-Type: application/json' \
-d '{"username":"zain","email":"zain@example.com","password":"12345"}'
```

### Login

```bash
curl -X POST http://127.0.0.1:8000/api/accounts/login/ \
-H 'Content-Type: application/json' \
-d '{"email":"zain@example.com","password":"12345"}'
```

### Create Content

```bash
curl -X POST http://127.0.0.1:8000/api/contents/ \
-H 'Authorization: Bearer <your_access_token>' \
-H 'Content-Type: application/json' \
-d '{"title":"Avengers","slug":"avengers","type":"MOVIE","genres":[1,2]}'
```

### Get Contents

```bash
curl http://127.0.0.1:8000/api/contents/
```

---

## **Permissions**

* **Staff Users**: Can create, update, delete content & genres
* **Authenticated Users**: Can view contents
* **Anonymous Users**: No access

---

## **How to Test in Django Shell**

```python
from contents.models import Content, Genre
g1 = Genre.objects.create(name='Action')
g2 = Genre.objects.create(name='Sci-Fi')
movie = Content.objects.create(title='Avengers', slug='avengers', type='MOVIE')
movie.genres.add(g1, g2)
```

---

## **Future Improvements**

* Add **Watchlist API**
* Add **Payment Gateway Integration**
* Add **Streaming Links**

---

### Author

**Zain (Enigmatix)**
