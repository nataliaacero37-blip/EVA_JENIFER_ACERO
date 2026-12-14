import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('servicios', '0004_promocion_servicio'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.RenameField(
            model_name='calificacion',
            old_name='cliente',
            new_name='cliente_nombre',
        ),
        migrations.AlterField(
            model_name='calificacion',
            name='cliente_nombre',
            field=models.CharField(max_length=150, verbose_name='Nombre del cliente (respaldo)'),
        ),
        migrations.AddField(
            model_name='calificacion',
            name='cliente',
            field=models.ForeignKey(
                null=True,
                blank=True,
                on_delete=django.db.models.deletion.SET_NULL,
                related_name='calificaciones',
                to=settings.AUTH_USER_MODEL,
                verbose_name='Cliente',
            ),
        ),
    ]