E-Commerce Website (Django Project)

A full-stack E-Commerce web application built using Django. This project includes product browsing, cart management, checkout, authentication, and order handling.

🚀 Features
👤 User Registration & Login
🛍️ Product Listing & Categories
🛒 Add to Cart & Remove from Cart
❤️ Wishlist Functionality
📦 Order Placement & Payment
🏠 Address Management
🔐 Password Change & Authentication
🧾 Checkout System
🛠️ Admin Panel for Product Management
🏗️ Tech Stack
Frontend: HTML, CSS, Bootstrap, JavaScript
Backend: Django (Python)
Database: SQLite3
Static Files: CSS, JS, Images
Media Files: Product images, videos
📂 Project Structure
E-commerce-website/
│
├── demoapp/           # Main application (models, views, templates)
├── firstproject/      # Django project settings
├── media/             # Uploaded media files
├── static/            # Static files (CSS, JS)
├── templates/         # Global templates
├── manage.py          # Django management script
└── db.sqlite3         # Database
⚙️ Installation & Setup

Follow these steps to run the project locally:

1️⃣ Clone the repository
git clone https://github.com/your-username/ecommerce-website.git
cd ecommerce-website
2️⃣ Create virtual environment
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
3️⃣ Install dependencies
pip install django
4️⃣ Run migrations
python manage.py makemigrations
python manage.py migrate
5️⃣ Create superuser
python manage.py createsuperuser
6️⃣ Run the server
python manage.py runserver

Open in browser:

http://127.0.0.1:8000/
🔑 Admin Panel

Access admin dashboard here:

http://127.0.0.1:8000/admin/

Use your superuser credentials.
