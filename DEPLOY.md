# 🚀 Railway Deployment - Sürətli Başlanğıc

## 5 Addımda Deploy

### 1. GitHub-a Push Edin
```bash
git add .
git commit -m "Railway deployment"
git push origin main
```

### 2. Railway-də Project Yaradın
1. [railway.app](https://railway.app) - daxil olun (GitHub ilə)
2. "New Project" → "Deploy from GitHub repo"
3. Repository-nizi seçin
4. "Deploy" basın

### 3. PostgreSQL Database Əlavə Edin
1. Railway dashboard-da "New" → "Database" → "PostgreSQL"
2. Database avtomatik yaradılacaq

### 4. Environment Variables Təyin Edin
Railway dashboard-da "Variables" tab-ında:

```bash
SECRET_KEY=your-secret-key-here
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com,*.railway.app
CSRF_TRUSTED_ORIGINS=https://yourdomain.com,https://www.yourdomain.com
ADMIN_URL=admin/
```

**Secret Key yaratmaq:**
```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

### 5. Domain Əlavə Edin
1. "Settings" → "Domains"
2. "Custom Domain" → Domain-inizi əlavə edin
3. DNS records əlavə edin (Railway göstərəcək)

## ✅ Hazırdır!

Proyektiniz deploy olundu! Hər GitHub push-da avtomatik deploy olunacaq.

## 🔧 Əlavə Əməliyyatlar

### Superuser Yaratma
```bash
railway run python manage.py createsuperuser
```

### Migration-ları Manual Çalıştırma
```bash
railway run python manage.py migrate
```

### Log-ları Görmək
Railway dashboard-da "Deployments" → "View Logs"

## 📝 Qeydlər

- **CI/CD**: Railway GitHub ilə birləşdirildikdə avtomatik aktivdir
- **Database**: Railway avtomatik `DATABASE_URL` təyin edir
- **Static Files**: WhiteNoise ilə avtomatik serve edilir
- **Migrations**: Hər deploy-da avtomatik çalışır

## 🆘 Problem?

Detallı təlimatlar üçün `RAILWAY_DEPLOYMENT.md` faylına baxın.

