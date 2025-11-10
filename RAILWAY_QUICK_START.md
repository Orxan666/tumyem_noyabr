# 🚀 Railway Deployment - Sürətli Başlanğıc

Repository hazırdır: [https://github.com/Orxan666/tumyemaz](https://github.com/Orxan666/tumyemaz)

## ⚡ 5 Addımda Deploy

### 1️⃣ Railway Account Yaratma
1. [railway.app](https://railway.app) saytına gedin
2. "Login" → "Login with GitHub"
3. GitHub account ilə daxil olun

### 2️⃣ Project Yaradma
1. Railway dashboard-da "New Project" düyməsini basın
2. "Deploy from GitHub repo" seçin
3. Repository-nizi seçin: `Orxan666/tumyemaz`
4. "Deploy" düyməsini basın
5. Railway avtomatik deploy etməyə başlayacaq

### 3️⃣ PostgreSQL Database Əlavə Etmə
1. Railway dashboard-da proyektinizə daxil olun
2. "New" düyməsini basın
3. "Database" → "Add PostgreSQL" seçin
4. Database avtomatik yaradılacaq
5. `DATABASE_URL` environment variable kimi avtomatik əlavə ediləcək

### 4️⃣ Environment Variables Təyin Etmə
Railway dashboard-da proyektinizin yanında "Variables" tab-ına gedin və aşağıdakı variables-ları əlavə edin:

**Hər bir variable üçün:**
1. "New Variable" düyməsini basın
2. Name və Value daxil edin
3. "Add" düyməsini basın

**Əlavə ediləcək Variables:**
```
SECRET_KEY = )v8%$)ojulj%ir(byq%=o8rg3mj^q^&3%%0dv1d0epc6ag&8(n
DEBUG = False
ALLOWED_HOSTS = tumyem.az, www.tumyem.az, *.railway.app
CSRF_TRUSTED_ORIGINS = https://tumyem.az, https://www.tumyem.az
ADMIN_URL = x8k#m9$p2@21%vn4&w7q!z5r/sdvdsv
```

**Qeyd:** `DATABASE_URL` avtomatik əlavə ediləcək (PostgreSQL database əlavə edəndə)

### 5️⃣ Domain Əlavə Etmə (tumyem.az)
1. Railway dashboard-da proyektinizə daxil olun
2. "Settings" tab-ına gedin
3. "Domains" bölməsinə gedin
4. "Custom Domain" düyməsini basın
5. `tumyem.az` yazın və "Add" basın
6. Railway sizə DNS records göstərəcək

**DNS Records əlavə edin:**
Domain provider-inizdə (Cloudflare, Namecheap, və s.) aşağıdakı DNS records əlavə edin:
- **CNAME Record**: `@` → Railway-in verdiyi CNAME dəyəri
- **CNAME Record**: `www` → Railway-in verdiyi CNAME dəyəri

**Qeyd:** DNS propagasiya 5-30 dəqiqə çəkə bilər

## ✅ Deployment Yoxlama

1. Railway dashboard-da "Deployments" tab-ına gedin
2. Deployment status-unu yoxlayın
3. "View Logs" düyməsi ilə log-ları görün
4. Deployment uğurla bitdikdə, Railway sizə URL verəcək

## 🔐 Superuser Yaratma

Admin panel-ə daxil olmaq üçün superuser yaratmalısınız:

### Railway CLI ilə:
```bash
# Railway CLI quraşdırma
npm install -g @railway/cli

# Railway-a login
railway login

# Proyektə bağlanma
railway link

# Superuser yaratma
railway run python manage.py createsuperuser
```

### Və ya Railway Dashboard-dan:
1. Railway dashboard-da proyektinizə daxil olun
2. "Deployments" → "View Logs"
3. "Shell" tab-ına gedin
4. Aşağıdakı command-ları çalıştırın:
```bash
python manage.py migrate
python manage.py createsuperuser
```

## 🌐 Saytı Test Etmək

1. Railway dashboard-da proyektinizin URL-inə daxil olun
2. Və ya domain-inizə daxil olun: `https://tumyem.az`
3. Admin panel-ə daxil olun: `https://tumyem.az/x8k#m9$p2@vn4&w7q!z5r/`

## 🎉 Hazırdır!

Proyektiniz Railway-də deploy olundu! İndi:
- ✅ Hər GitHub push-da avtomatik deploy olunacaq
- ✅ Domain-iniz işləyir
- ✅ CI/CD aktivdir

## 🔧 Əlavə Əməliyyatlar

### Migration-ları Manual Çalıştırmaq:
```bash
railway run python manage.py migrate
```

### Log-ları Görmək:
Railway dashboard-da "Deployments" → "View Logs"

### Environment Variables Dəyişdirmək:
Railway dashboard-da "Variables" tab-ında dəyişiklik edin

## 🆘 Problem Olarsa?

1. **Deployment xətası**: Railway dashboard-da "Logs" bölməsində xəta loglarını yoxlayın
2. **Database xətası**: PostgreSQL database-in əlavə edildiyini yoxlayın
3. **Static files problemi**: `collectstatic` command-inin çalışdığını yoxlayın
4. **Domain işləmir**: DNS records-un düzgün əlavə edildiyini yoxlayın

## 📝 Yadda Saxlayın

- Railway dashboard: [railway.app](https://railway.app)
- GitHub repository: [github.com/Orxan666/tumyemaz](https://github.com/Orxan666/tumyemaz)
- Domain: `tumyem.az`
- Admin URL: `https://tumyem.az/x8k#m9$p2@vn4&w7q!z5r/`
- CI/CD: Avtomatik aktiv (GitHub push-da)

