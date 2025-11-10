# 🚀 Növbəti Addımlar - Railway Deployment

## ✅ 1. SECRET_KEY Yaratmaq

Əvvəlcə Django SECRET_KEY yaratmalısınız:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Bu command bir secret key yaradacaq. Onu kopyalayın (növbəti addımda lazım olacaq).

## 📤 2. GitHub-a Push Etmək

Proyekti GitHub repository-nizə push edin:

```bash
git add .
git commit -m "Railway deployment hazırlığı"
git push origin main
```

**Qeyd:** Əgər GitHub repository yoxdursa:
```bash
git remote add origin https://github.com/yourusername/yourrepo.git
git push -u origin main
```

## 🌐 3. Railway Account Yaratmaq

1. [railway.app](https://railway.app) saytına gedin
2. "Login" düyməsini basın
3. "Login with GitHub" seçin
4. GitHub account ilə daxil olun

## 🚂 4. Railway-də Project Yaratmaq

1. Railway dashboard-da "New Project" düyməsini basın
2. "Deploy from GitHub repo" seçin
3. Repository-nizi seçin (tumyem)
4. "Deploy" düyməsini basın
5. Railway avtomatik deploy etməyə başlayacaq

## 🗄️ 5. PostgreSQL Database Əlavə Etmək

1. Railway dashboard-da "New" düyməsini basın
2. "Database" → "Add PostgreSQL" seçin
3. Database avtomatik yaradılacaq
4. `DATABASE_URL` environment variable kimi avtomatik əlavə ediləcək

## ⚙️ 6. Environment Variables Təyin Etmək

Railway dashboard-da proyektinizin yanında "Variables" tab-ına gedin və aşağıdakı variables-ları əlavə edin:

### Əlavə Ediləcək Variables:

```
SECRET_KEY=your-generated-secret-key-here
DEBUG=False
ALLOWED_HOSTS=tumyem.az,www.tumyem.az,*.railway.app
CSRF_TRUSTED_ORIGINS=https://tumyem.az,https://www.tumyem.az
ADMIN_URL=x8k#m9$p2@vn4&w7q!z5r/
```

**Qeydlər:**
- `SECRET_KEY` - 1-ci addımda yaratdığınız secret key-i qoyun
- `ALLOWED_HOSTS` - `*.railway.app` test üçün əlavə edildi (isteğe bağlı, silə bilərsiniz)
- `ADMIN_URL` - Admin panel URL-iniz (`.example.env`-dəki kimi)
- `CSRF_TRUSTED_ORIGINS` - Domain-iniz üçün

### Railway-də Variable Əlavə Etmək:

1. Railway dashboard-da proyektinizə daxil olun
2. "Variables" tab-ına gedin
3. "New Variable" düyməsini basın
4. Hər bir variable üçün:
   - **Name**: `SECRET_KEY` (və s.)
   - **Value**: Dəyəri yazın
5. "Add" düyməsini basın

## 🌍 7. Domain Əlavə Etmək (tumyem.az)

1. Railway dashboard-da proyektinizə daxil olun
2. "Settings" tab-ına gedin
3. "Domains" bölməsinə gedin
4. "Custom Domain" düyməsini basın
5. `tumyem.az` yazın və "Add" basın
6. Railway sizə DNS records göstərəcək

### DNS Records Əlavə Etmək:

Domain provider-inizdə (məsələn, Cloudflare, Namecheap, və s.) aşağıdakı DNS records əlavə edin:

**CNAME Record:**
- **Name**: `@` və ya `tumyem.az`
- **Value**: Railway-in verdiyi CNAME dəyəri (məsələn: `xxxxx.railway.app`)
- **TTL**: 3600

**WWW üçün CNAME:**
- **Name**: `www`
- **Value**: Railway-in verdiyi CNAME dəyəri (eyni)
- **TTL**: 3600

**Qeyd:** DNS records propagasiya olunması 5-30 dəqiqə çəkə bilər.

## ✅ 8. Deployment-i Yoxlamaq

1. Railway dashboard-da "Deployments" tab-ına gedin
2. Deployment status-unu yoxlayın
3. "View Logs" düyməsi ilə log-ları görün
4. Deployment uğurla bitdikdə, Railway sizə URL verəcək

## 🔐 9. Superuser Yaratmaq

Admin panel-ə daxil olmaq üçün superuser yaratmalısınız:

### Railway CLI ilə:

```bash
# Railway CLI quraşdırma (bir dəfə)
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

## 🌐 10. Saytı Test Etmək

1. Railway dashboard-da proyektinizin URL-inə daxil olun
2. Və ya domain-inizə daxil olun: `https://tumyem.az`
3. Admin panel-ə daxil olun: `https://tumyem.az/x8k#m9$p2@vn4&w7q!z5r/`

## 🎉 Hazırdır!

Proyektiniz Railway-də deploy olundu! İndi:
- Hər GitHub push-da avtomatik deploy olunacaq
- Domain-iniz işləyir
- CI/CD aktivdir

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
- Domain: `tumyem.az`
- Admin URL: `https://tumyem.az/x8k#m9$p2@vn4&w7q!z5r/`
- CI/CD: Avtomatik aktiv (GitHub push-da)

