from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='Restaurant',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=150, verbose_name='Назва')),
                ('specialization', models.CharField(max_length=100, verbose_name='Спеціалізація')),
                ('address', models.CharField(max_length=255, verbose_name='Адреса')),
                ('website', models.URLField(blank=True, null=True, verbose_name='Вебсайт')),
                ('phone', models.CharField(max_length=30, verbose_name='Контактний телефон')),
            ],
            options={
                'verbose_name': 'Ресторан',
                'verbose_name_plural': 'Ресторани',
                'ordering': ['name'],
            },
        ),
    ]
