# فلانو — نسخهٔ Django

نسخهٔ آغازین فلانو برای کشف کافه‌ها، رستوران‌ها، کارگاه‌ها و تجربه‌های تهران. رابط فارسی و راست‌به‌چپ است و با قالب‌های Django، CSS و JavaScript مرورگر ساخته شده است.

## پیش‌نیازها

- Python 3.10 یا جدیدتر
- دسترسی به ترمینال در پوشهٔ پروژه

## راه‌اندازی در Windows (PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```

فایل `.env` را باز کن و `SECRET_KEY` را با یک مقدار تصادفی بلند عوض کن. برای نمونه می‌توانی این دستور را اجرا کنی و خروجی را در `.env` بگذاری:

```powershell
python -c "import secrets; print(secrets.token_urlsafe(48))"
```

سپس پایگاه داده و مدیر محلی را بساز و برنامه را اجرا کن:

```powershell
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

وب‌سایت در `http://127.0.0.1:8000/` و پنل مدیریت در `http://127.0.0.1:8000/admin/` در دسترس است.

## راه‌اندازی در macOS یا Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
cp .env.example .env
```

مقدار `SECRET_KEY` در `.env` را با یک کلید تصادفی بلند جایگزین کن. سپس:

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## مدیریت محتوا

پس از ورود به `/admin/` دسته‌های «کافه‌ها»، «رستوران‌ها»، «کارگاه‌ها» و «تجربه‌های تازه» را ببین یا بساز. مکان‌ها تا وقتی مدیر آن‌ها را منتشر نکند در سایت نمایش داده نمی‌شوند. نظرهای کاربران نیز ابتدا در انتظار تأیید مدیر می‌مانند.

برای هر مکان فقط داده‌های تأییدشده را وارد کن. فیلدهای نامعلوم در صفحه با «ثبت نشده» نمایش داده می‌شوند. پروفایل‌ها و درخواست‌های کسب‌وکار در پنل مدیریت خصوصی هستند؛ اطلاعات تماس صاحبان کسب‌وکار به صفحه‌های عمومی منتقل نمی‌شود.

صفحهٔ کشف وقتی هنوز مکانی منتشر نشده باشد، حالت خالی نشان می‌دهد. تصاویر اولیهٔ دسته‌ها و تصویر Hero منابع نمایشی بسته هستند؛ آن‌ها معرفی یک کسب‌وکار واقعی نیستند و با برچسب «تصویر نمونه/نمایشی» آمده‌اند. عکس‌های اصلی مکان‌ها را از پنل مدیریت بارگذاری کن. رسانه‌های بارگذاری‌شده در `media/` ذخیره می‌شوند و فقط در حالت توسعه به‌وسیلهٔ Django سرو می‌شوند.

## تنظیمات

مقادیر اصلی از متغیرهای محیط یا فایل محلی `.env` خوانده می‌شوند:

- `DEBUG`: در توسعه `True` و برای استقرار `False`
- `SECRET_KEY`: کلید محرمانهٔ Django؛ آن را در مخزن یا ZIP قرار نده
- `ALLOWED_HOSTS`: نام میزبان‌های مجاز با جداکنندهٔ ویرگول
- `TIME_ZONE`: منطقهٔ زمانی؛ پیش‌فرض `Asia/Tehran` است

پایگاه دادهٔ پیش‌فرض SQLite است. برای انتقال به PostgreSQL کافی است تنظیم `DATABASES` در `flano/settings.py` و درایور PostgreSQL محیط استقرار را پیکربندی کنی.

## مسیرهای اصلی

- `/` صفحهٔ اصلی
- `/discover/` جست‌وجو و فیلتر تجربه‌ها
- `/discover/<slug>/` جزئیات یک تجربه
- `/lists/` فهرست شخصی و پیوند اشتراک
- `/accounts/signup/` و `/accounts/login/` ساخت حساب و ورود
- `/business/request/` ثبت یا اصلاح اطلاعات کسب‌وکار
- `/business/<slug>/` پروفایل عمومی کسب‌وکارهای تأییدشده
- `/about/`، `/how-it-works/`، `/for-business/` و `/contact/` صفحه‌های ثابت
- `/admin/` پنل مدیریت Django

فرم‌ها با CSRF و اعتبارسنجی سمت سرور محافظت می‌شوند. سایت برای کارکرد پایه به پرداخت، پیامک، سرویس نقشه یا API بیرونی وابسته نیست.
