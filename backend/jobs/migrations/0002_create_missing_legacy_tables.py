from django.db import migrations


def create_missing_tables(apps, schema_editor):
    """Create legacy tables only when absent; never replace existing user data."""
    connection = schema_editor.connection
    existing = set(connection.introspection.table_names())
    Company = apps.get_model('jobs', 'Company')
    Category = apps.get_model('jobs', 'Category')
    Job = apps.get_model('jobs', 'Job')
    for model in (Company, Category, Job):
        if model._meta.db_table not in existing:
            schema_editor.create_model(model)
            existing.add(model._meta.db_table)


class Migration(migrations.Migration):
    dependencies = [('jobs', '0001_initial')]
    operations = [migrations.RunPython(create_missing_tables, migrations.RunPython.noop)]
