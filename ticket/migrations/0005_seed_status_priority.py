from django.db import migrations


def seed(apps, schema_editor):
    Status = apps.get_model('ticket', 'Status')
    Priority = apps.get_model('ticket', 'Priority')
    for name in ['باز', 'در انتظار پاسخ', 'پاسخ داده شد', 'بسته']:
        if not Status.objects.filter(name=name).exists():
            Status.objects.create(name=name)
    for name in ['عادی', 'مهم', 'فوری']:
        if not Priority.objects.filter(name=name).exists():
            Priority.objects.create(name=name)


class Migration(migrations.Migration):
    dependencies = [('ticket', '0004_alter_chatticket_ticket')]
    operations = [migrations.RunPython(seed, migrations.RunPython.noop)]
