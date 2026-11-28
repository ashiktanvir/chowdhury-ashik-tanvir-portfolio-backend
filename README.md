Technology:
Backend
Python 3.10+
Django
Django REST Framework
SimpleJWT
django-filter
django-cors-headers
Pillow
python-decouple
PostgreSQL

Frontend
- React 18
- Vite
- React Router
- Axios
- TanStack React Query
- Context API
- Tailwind CSS
- react-icons


Our approach
We’ll follow the 8-hour plan we established:
Phase 1 — Backend
1. Django project setup
2. Django app + database
3. Models
4. Django Admin
5. DRF serializers
6. API views & URLs
7. JWT authentication
8. Custom permissions
9. Filtering/search/ordering
10. Middleware
11. Test APIs with Postman
Phase 2 — Frontend
12. React + Vite setup
13. React Router
14. Axios instance
15. React Query
16. Context API
17. Tailwind design system
18. Public portfolio pages
19. Blog
20. Contact
Phase 3 — Owner/Admin
21. Login
22. ProtectedRoute
23. Dashboard
24. CRUD
25. Comment moderation
26. Profile management
Phase 4 — Final
27. Security testing
28. Responsive testing
29. Git commits
30. README
31. Final acceptance testing
32. Demo preparation



                 DevFolio
                    │
          ┌─────────┴─────────┐
          │                   │
       Frontend             Backend
        React                Django
          │                   │
     React Router             DRF
          │                   │
     Context API          SimpleJWT
          │                   │
    React Query              ORM
          │                   │
        Axios              SQLite
          │                   │
          └────── REST API ──┘


==================pgadmin4==================
Host name/address: localhost
Port: 5432
Maintenance database: postgres
Username: postgres

===================Installation=============================
1. /usr/local/bin/python3.12 -m venv venv
2. source /Users/Tarvir/GIT/personal/Ostad/own.portfolio.blog/backend/venv/bin/activate
3. python -m pip install --upgrade pip
4. python -m pip install --upgrade pip

=================Django======================
1. python -m pip install django djangorestframework djangorestframework-simplejwt django-filter django-cors-headers pillow python-decouple "psycopg[binary]"
2. python -m django --version
3. python -m pip install "django>=5.2,<5.3"
4. python -m pip show psycopg

==================PROJECT==================

1. django-admin startproject config .
2. python manage.py check
3. python -m pip install python-decouple
4. touch .env
5. python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
6. python manage.py check

========================DB====================
1. python manage.py migrate

==================Creating App==============
python manage.py startapp core

================Verify==================
python manage.py check

python manage.py check
