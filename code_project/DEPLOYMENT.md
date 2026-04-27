# 🚀 Django Deployment Guide (AWS / Linux Server)

## 📌 Overview

This project is a Django web application.
Deployment requires:

* Python 3
* Gunicorn
* Nginx
* PostgreSQL (recommended)

---

# 🧱 STEP 1: Install Dependencies

```bash
sudo apt update
sudo apt install python3-pip python3-venv nginx unzip
```

---

# 📂 STEP 2: Upload Project

Upload project ZIP and extract:

```bash
unzip project.zip
cd project_folder
```

---

# 🐍 STEP 3: Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

---

# 📦 STEP 4: Install Requirements

```bash
pip install -r requirements.txt
```

---

# ⚙️ STEP 5: Setup Environment Variables

Create `.env` file using `.env.example`:

```bash
cp .env.example .env
nano .env
```

Fill all required values.

---

# 🗄️ STEP 6: Setup Database

Configure PostgreSQL and update `.env`.

Then run:

```bash
python manage.py migrate
```

---

# 👤 STEP 7: Create Admin User

```bash
python manage.py createsuperuser
```

---

# 🎨 STEP 8: Collect Static Files

```bash
python manage.py collectstatic
```

---

# 🖼️ STEP 9: Setup Media Directory

```bash
mkdir -p media
chmod -R 755 media
```

---

# 🚀 STEP 10: Run Gunicorn

```bash
gunicorn projectname.wsgi:application --bind 127.0.0.1:8000
```

---

# 🌐 STEP 11: Configure Nginx

Create config:

```bash
sudo nano /etc/nginx/sites-available/projectname
```

Paste:

```nginx
server {
    listen 80;
    server_name yourdomain.com;

    client_max_body_size 20M;

    location /static/ {
        alias /path/to/project/staticfiles/;
    }

    location /media/ {
        alias /path/to/project/media/;
    }

    location / {
        proxy_pass http://127.0.0.1:8000;

        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }
}
```

Enable:

```bash
sudo ln -s /etc/nginx/sites-available/projectname /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

---

# 🔐 STEP 12: Enable HTTPS (Optional)

```bash
sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx
```

---

# ⚠️ STEP 13: Production Settings

Ensure in `settings.py`:

```python
DEBUG = False
ALLOWED_HOSTS = ['yourdomain.com']
```

---

# 🧪 STEP 14: Final Checks

* Website loads
* Static files working
* Images loading
* Forms working
* Admin accessible

---

# ❗ Common Issues

| Issue           | Fix               |
| --------------- | ----------------- |
| CSS not loading | run collectstatic |
| Images missing  | check media path  |
| 502 error       | start Gunicorn    |
| DB error        | check credentials |

---

# ✅ Deployment Complete

Your Django project is now live 🚀
