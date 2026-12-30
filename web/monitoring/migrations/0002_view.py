from django.db import migrations

class Migration(migrations.Migration):
    dependencies = [('monitoring','0001_initial')]
    operations = [migrations.RunSQL(
        'CREATE VIEW v_event AS SELECT tenant_id, created_at, event_id, alias, event_type, '
        'risk_level, response_status, restricted_until, ai_summary FROM lab_sample',
        'DROP VIEW v_event')]
