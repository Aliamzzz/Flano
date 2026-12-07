from django.contrib import messages
from django.shortcuts import redirect, render
from places.models import Category, Place
from .forms import ContactForm


def home(request):
    categories = Category.objects.filter(is_active=True)
    featured_places = Place.objects.filter(is_published=True).select_related("category").prefetch_related("photos", "features")[:3]
    return render(request, "core/home.html", {"categories": categories, "featured_places": featured_places})


def about(request):
    return render(request, "core/page.html", {"eyebrow": "دربارهٔ فلانو", "title": "شهرت را از نگاه تازه ببین", "intro": "فلانو راهی برای پیدا کردن تجربه‌های شهری و ساختن برنامه‌هایی است که با سلیقه و زمان تو جور درمی‌آیند.", "sections": [("کشف با آگاهی", "اطلاعات روشن دربارهٔ محله، امکانات و شیوهٔ مراجعه کمک می‌کند انتخابت را با خیال راحت‌تری انجام بدهی."), ("برنامه‌ریزی باهم", "تجربه‌ها را در فهرست‌های شخصی جمع کن و با دوستانت برای یک قرار تازه هماهنگ شو." )]})


def how_it_works(request):
    return render(request, "core/page.html", {"eyebrow": "راهنمای فلانو", "title": "چطور کار می‌کند؟", "intro": "از جست‌وجو شروع کن، گزینه‌ها را با هم بسنج و تجربه‌های دلخواهت را در یک فهرست نگه دار.", "sections": [("۱. پیدا کن", "دسته، محله یا ویژگی موردنظرت را انتخاب کن. اطلاعات نامعلوم به‌روشنی مشخص می‌شوند."), ("۲. بررسی کن", "نشانی، امکانات و اطلاعات مراجعه را در صفحهٔ هر تجربه ببین."), ("۳. باهم برنامه بریز", "فهرستت را خصوصی نگه دار یا با یک لینک برای دیگران بفرست.")]})


def business_info(request):
    return render(request, "core/page.html", {"eyebrow": "برای کسب‌وکارها", "title": "اطلاعات درست، انتخاب بهتر", "intro": "صاحبان کسب‌وکار می‌توانند اطلاعات تازه ثبت کنند یا جزئیات موجود را برای بررسی بفرستند.", "sections": [("روند بررسی", "هر درخواست ابتدا خصوصی می‌ماند. مدیر فلانو آن را بررسی می‌کند و اطلاعات فقط پس از تأیید منتشر می‌شوند."), ("چه چیزهایی بفرستم؟", "نام و دستهٔ کسب‌وکار، محله، نشانی، ساعت فعالیت، امکانات و راه ارتباطی را ثبت کن. اطلاعات تماس فقط برای پیگیری درخواست استفاده می‌شود.")]})


def contact(request):
    form = ContactForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "پیامت ثبت شد و برای بررسی به تیم فلانو رسید.")
        return redirect("core:contact")
    return render(request, "core/contact.html", {"form": form})
