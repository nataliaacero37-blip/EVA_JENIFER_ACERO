from django.db import migrations


def poblar_cliente(apps, schema_editor):
    Calificacion = apps.get_model('servicios', 'Calificacion')
    Usuario = apps.get_model('usuarios', 'Usuario')

    for calificacion in Calificacion.objects.all():
        nombre = calificacion.cliente_nombre.strip()
        if not nombre:
            continue

        match = None
        for usuario in Usuario.objects.all():
            nombre_completo = f"{usuario.first_name} {usuario.last_name}".strip()
            if nombre_completo.lower() == nombre.lower():
                match = usuario
                break

        if match:
            calificacion.cliente = match
            calificacion.save(update_fields=['cliente'])


def revertir(apps, schema_editor):
    pass


class Migration(migrations.Migration):

    dependencies = [
        ('servicios', '0005_calificacion_cliente_fk'),
    ]

    operations = [
        migrations.RunPython(poblar_cliente, revertir),
    ]