# 📝 .env və .example.env Fərqi

## 🔍 Fərq Nədir?

### `.example.env` (Nümunə Fayl)
- ✅ **GitHub-a commit olunur** (nümunə kimi)
- ✅ **Real məlumatlar YOXDUR** (yalnız nümunə)
- ✅ **Team üçün guide** (hansı variables lazımdır)
- ❌ **SECRET_KEY, password və s. YOXDUR**

### `.env` (Real Fayl)
- ❌ **GitHub-a commit OLUNMUR** (`.gitignore`-da)
- ✅ **Real məlumatlar BURADADIR** (SECRET_KEY, password və s.)
- ✅ **Lokal development üçün**
- ✅ **Hər developer öz `.env` faylını yaradır**

## 🔐 Təhlükəsizlik

**ÇOX VACİBDİR:**
- `.example.env`-də **HEÇ VAXT** real SECRET_KEY, password və s. yazmayın!
- Real məlumatları yalnız `.env` faylına yazın (bu fayl GitHub-a commit olunmur)

## 🚀 Railway Deployment

Railway-də environment variables-ları **dashboard-dan** təyin edirik:

1. Railway dashboard-da "Variables" tab-ına gedin
2. Hər bir variable əlavə edin:
   - `SECRET_KEY=real-secret-key`
   - `DEBUG=False`
   - `ALLOWED_HOSTS=tumyem.az,www.tumyem.az`
   - və s.

**QEYD:** 
- ✅ Railway-də `.env` faylına **EHTİYAC YOXDUR**! 
- ✅ Variables-ları dashboard-dan təyin edirik
- ✅ Railway avtomatik bu variables-ları system environment variables kimi təyin edir
- ✅ Django `settings.py`-də `getenv()` ilə bu variables-ları oxuyur

## 📋 İş Prinsipi

### Railway Production (Deployment)
1. Railway dashboard-da "Variables" tab-ına gedin
2. Environment variables-ları əlavə edin
3. Railway avtomatik bu variables-ları **system environment variables** kimi təyin edir
4. Django `settings.py`-də `getenv()` ilə bu variables-ları oxuyur
5. ✅ **`.env` faylına EHTİYAC YOXDUR!**

### Lokal Development (Kompyutərinizdə - İSTEĞE BAĞLI)
**Əgər yalnız Railway-də deploy edəcəksinizsə və lokal development etməyəcəksiniz:**
- ❌ `.env` faylına **EHTİYAC YOXDUR**
- ✅ Yalnız Railway-də variables-ları təyin edin

**Əgər lokalda da development/test edəcəksinizsə:**
1. `.example.env` faylını kopyalayın: `cp .example.env .env`
2. `.env` faylında real dəyərləri yazın
3. Django avtomatik `.env` faylını oxuyur (`manage.py` və `wsgi.py`-də `dotenv.load_dotenv()` var)
4. Lokalda `python manage.py runserver` çalışdıra bilərsiniz

## ✅ Yoxlama

**`.gitignore`-da `.env` olmalıdır:**
```
.env
```

**`.example.env` GitHub-da olmalıdır** (nümunə kimi)

**`.env` GitHub-da OLMAMALIDIR** (təhlükəsizlik üçün)

## 🎯 Nə Etmək Lazımdır?

### Railway Deployment üçün:
1. ✅ `.example.env` təmizləndi (yalnız nümunə)
2. ✅ Railway-də variables-ları dashboard-dan təyin edin
3. ❌ **`.env` faylına EHTİYAC YOXDUR** (Railway-də)

### Lokal Development üçün (isteğe bağlı):
1. Əgər lokalda test edəcəksinizsə: `.example.env`-i kopyalayıb `.env` yaradın
2. `.env` faylında real dəyərləri yazın
3. Lokalda `python manage.py runserver` çalıştıra bilərsiniz

## ⚠️ Xəbərdarlıq

Əgər `.example.env`-də real SECRET_KEY yazılıbsa və GitHub-a push etmisinizsə:
1. GitHub-dan faylı silin
2. Yeni SECRET_KEY yaradın
3. `.env` faylında yeni SECRET_KEY istifadə edin
4. Railway-də yeni SECRET_KEY təyin edin

