from django.db import migrations


def create_categories(apps, schema_editor):
    Category = apps.get_model("places", "Category")
    defaults = [
        ("کافه‌ها", "cafe", "برای یک مکثِ خوش‌طعم", 1),
        ("رستوران‌ها", "restaurant", "طعم‌های تازه در شهر", 2),
        ("کارگاه‌ها", "workshop", "چیزی را با دست‌های خودت بساز", 3),
        ("تجربه‌های تازه", "experience", "یک مسیرِ نرفته را امتحان کن", 4),
    ]
    for title, slug, description, order in defaults:
        Category.objects.get_or_create(slug=slug, defaults={"title": title, "description": description, "order": order})


def remove_categories(apps, schema_editor):
    Category = apps.get_model("places", "Category")
    Category.objects.filter(slug__in=["cafe", "restaurant", "workshop", "experience"]).delete()


class Migration(migrations.Migration):
    dependencies = [("places", "0001_initial")]
    operations = [migrations.RunPython(create_categories, remove_categories)]
