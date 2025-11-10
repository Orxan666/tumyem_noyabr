# Railway Deployment Guide

Bu guide Django proyektinizi Railway-də deploy etmək üçün hazırlanmışdır.

## 🚀 Deployment Addımları

### 1. GitHub Repository Hazırlığı

```bash
# Proyekti GitHub-a push edin
git add .
git commit -m "Railway deployment üçün hazır"
git push origin main
```

### 2. Railway Account Yaratma

1. [Railway.app](https://railway.app) saytına daxil olun
2. "Login" düyməsini basın
3. GitHub account ilə daxil olun

### 3. Yeni Project Yaratma

1. Railway dashboard-da "New Project" düyməsini basın
2. "Deploy from GitHub repo" seçin
3. Repository-nizi seçin
4. "Deploy" düyməsini basın

### 4. PostgreSQL Database Əlavə Etmə

1. Railway dashboard-da "New" düyməsini basın
2. "Database" -> "Add PostgreSQL" seçin
3. Database avtomatik yaradılacaq və `DATABASE_URL` environment variable kimi əlavə ediləcək

### 5. Environment Variables Təyin Etmə

Railway dashboard-da "Variables" tab-ında aşağıdakı environment variables-ları əlavə edin:

```
SECRET_KEY=your-very-secret-key-here (Django secret key generate edin)
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com,*.railway.app
CSRF_TRUSTED_ORIGINS=https://yourdomain.com,https://www.yourdomain.com
ADMIN_URL=admin/
```

**SECRET_KEY yaratmaq üçün:**
```python
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

### 6. Domain Əlavə Etmə

1. Railway dashboard-da "Settings" -> "Domains" bölməsinə gedin
2. "Generate Domain" düyməsini basın (test üçün) VƏ ya
3. "Custom Domain" düyməsini basın və domain-inizi əlavə edin
4. Domain üçün DNS records əlavə edin (Railway təlimatları göstərəcək)

### 7. Migration-ları Çalışdırma

Railway avtomatik deploy edəndə migration-lar çalışacaq. Əgər problem olarsa, Railway CLI ilə:

```bash
# Railway CLI quraşdırma
npm i -g @railway/cli

# Login
railway login

# Project-ə bağlanma
railway link

# Migration çalıştırma
railway run python manage.py migrate
```

### 8. Static Files

Static files WhiteNoise ilə avtomatik serve edilir. `collectstatic` command Railway build zamanı avtomatik çalışacaq.

### 9. Superuser Yaratma

```bash
railway run python manage.py createsuperuser
```

## 🔄 CI/CD (Avtomatik Deployment)

Railway GitHub ilə birləşdirildikdə avtomatik CI/CD aktivdir:

- **Hər push-da avtomatik deploy**: `main` branch-ə push edəndə avtomatik deploy olunur
- **Build avtomatik**: Railway `requirements.txt`-dən dependencies quraşdırır
- **Migration avtomatik**: Build zamanı migration-lar çalışır

## 📝 Environment Variables

Railway-də aşağıdakı environment variables-lar lazımdır:

| Variable | Təsvir | Nümunə |
|----------|--------|--------|
| `SECRET_KEY` | Django secret key | `django-insecure-...` |
| `DEBUG` | Debug mode | `False` |
| `ALLOWED_HOSTS` | İcazə verilən hostlar | `yourdomain.com,*.railway.app` |
| `CSRF_TRUSTED_ORIGINS` | CSRF üçün trusted origins | `https://yourdomain.com` |
| `ADMIN_URL` | Admin panel URL | `admin/` |
| `DATABASE_URL` | Database connection (Railway avtomatik təyin edir) | `postgresql://...` |
| `PORT` | Server port (Railway avtomatik təyin edir) | `8000` |

## 🛠️ Troubleshooting

### Problem: Static files görünmür
**Həll**: `STATIC_ROOT` düzgün təyin olunub. `collectstatic` command-inin çalışdığını yoxlayın.

### Problem: Database connection xətası
**Həll**: Railway-də PostgreSQL database-in əlavə edildiyini və `DATABASE_URL`-in mövcud olduğunu yoxlayın.

### Problem: 500 Error
**Həll**: Railway dashboard-da "Logs" bölməsində xəta loglarını yoxlayın. Çox vaxt environment variables problemi olur.

### Problem: Domain işləmir
**Həll**: DNS records-un düzgün konfiqurasiya olunduğunu yoxlayın. Railway dashboard-da domain status-unu yoxlayın.

## 📚 Əlavə Resurslar

- [Railway Documentation](https://docs.railway.app)
- [Django Deployment Checklist](https://docs.djangoproject.com/en/5.1/howto/deployment/checklist/)
- [WhiteNoise Documentation](https://whitenoise.readthedocs.io/)

## ✅ Deployment Checklist

- [ ] GitHub repository hazırdır
- [ ] Railway account yaradılıb
- [ ] Project Railway-də yaradılıb
- [ ] PostgreSQL database əlavə edilib
- [ ] Environment variables təyin edilib
- [ ] Domain əlavə edilib
- [ ] Migration-lar çalışdırılıb
- [ ] Superuser yaradılıb
- [ ] Static files collect edilib
- [ ] Test edilib

## 🎉 Hazırdır!

Proyektiniz Railway-də deploy olunub. Hər GitHub push-da avtomatik deploy olunacaq.

