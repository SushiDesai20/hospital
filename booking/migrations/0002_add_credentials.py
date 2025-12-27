from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("booking", "0001_initial"),
    ]

    operations = [
        migrations.AddField(
            model_name="doctor",
            name="username",
            field=models.CharField(default="", max_length=50, blank=True),
        ),
        migrations.AddField(
            model_name="doctor",
            name="password",
            field=models.CharField(default="", max_length=50, blank=True),
        ),
    ]
