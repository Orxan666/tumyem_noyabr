# 🔒 .gitignore - Təhlükəsizlik Qaydaları

## ✅ GitHub-a Commit OLUNMALI (Təhlükəsiz)

Bu fayllarda **təhlükəsiz məlumat YOXDUR**, GitHub-da olmalıdır:

### Railway Deployment Faylları:
- ✅ `Procfile` - Start command (təhlükəsiz)
- ✅ `railway.json` - Deployment konfiqurasiyası (təhlükəsiz)
- ✅ `nixpacks.toml` - Build konfiqurasiyası (təhlükəsiz)
- ✅ `runtime.txt` - Python versiyası (təhlükəsiz)
- ✅ `build.sh` - Build script (təhlükəsiz)
- ✅ `release.sh` - Release script (təhlükəsiz)

### Digər Fayllar:
- ✅ `requirements.txt` - Dependencies (təhlükəsiz)
- ✅ `.example.env` - Nümunə environment variables (təhlükəsiz)
- ✅ `manage.py` - Django management (təhlükəsiz)
- ✅ Kod faylları - `.py`, `.html`, `.css` və s. (təhlükəsiz)

## ❌ GitHub-a Commit OLUNMAMALI (Təhlükəsiz)

Bu fayllarda **təhlükəsiz məlumat VAR**, `.gitignore`-da olmalıdır:

### Environment Variables:
- ❌ `.env` - Real SECRET_KEY, password və s. (təhlükəsiz məlumat VAR)
- ❌ `.env.local` - Lokal environment variables
- ❌ `.env.production` - Production environment variables

### Database:
- ❌ `db.sqlite3` - Lokal database (təhlükəsiz məlumat VAR)

### Media Files:
- ❌ `media/` - Upload edilmiş fayllar (təhlükəsiz məlumat ola bilər)

### Build Files:
- ❌ `staticfiles/` - Collected static files
- ❌ `__pycache__/` - Python cache
- ❌ `*.pyc` - Compiled Python files

## 🔐 Təhlükəsizlik Prinsipləri

### 1. Railway Deployment Faylları:
- ✅ **GitHub-da olmalıdır** - Təhlükəsiz məlumat yoxdur
- ✅ **Team üçün faydalıdır** - Hər kəs deployment konfiqurasiyasını görə bilər
- ✅ **CI/CD üçün lazımdır** - Railway GitHub-dan oxuyur

### 2. Environment Variables:
- ❌ **GitHub-da OLMAMALIDIR** - Real SECRET_KEY, password və s.
- ✅ **Railway dashboard-da** - Təhlükəsiz şəkildə təyin edilir
- ✅ **`.example.env` GitHub-da** - Yalnız nümunə (real dəyərlər yoxdur)

### 3. Database:
- ❌ **GitHub-da OLMAMALIDIR** - Təhlükəsiz məlumat var
- ✅ **Railway PostgreSQL** - Təhlükəsiz şəkildə host edilir

## 📋 Hazırkı .gitignore

```gitignore
.env                    # ✅ Real environment variables (təhlükəsiz)
db.sqlite3              # ✅ Lokal database (təhlükəsiz)
__pycache__             # ✅ Python cache
media                   # ✅ Upload edilmiş fayllar
projectenv              # ✅ Virtual environment
staticfiles             # ✅ Collected static files
*.pyc                   # ✅ Compiled Python files
*.pyo                   # ✅ Compiled Python files
*.pyd                   # ✅ Compiled Python files
.Python                 # ✅ Python files
*.so                    # ✅ Shared objects
*.egg                   # ✅ Python eggs
*.egg-info              # ✅ Python egg info
dist                    # ✅ Distribution files
build                   # ✅ Build files
```

## ✅ Nəticə

**Railway deployment faylları GitHub-da olmalıdır:**
- `Procfile` ✅
- `railway.json` ✅
- `nixpacks.toml` ✅
- `runtime.txt` ✅
- `build.sh` ✅
- `release.sh` ✅

**Təhlükəsiz məlumatlar `.gitignore`-da olmalıdır:**
- `.env` ❌ (artıq `.gitignore`-da)
- `db.sqlite3` ❌ (artıq `.gitignore`-da)
- `media/` ❌ (artıq `.gitignore`-da)

## 🎯 Yadda Saxlayın

1. ✅ Railway faylları təhlükəsizdir → GitHub-da olmalıdır
2. ❌ `.env` faylı təhlükəsizdir → `.gitignore`-da olmalıdır
3. ✅ Real environment variables Railway dashboard-da təyin edilir

