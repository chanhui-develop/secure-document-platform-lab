import json
import secrets
from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from django.contrib.auth.models import User, Group
from django.db import transaction
from monitoring.models import Sample, Assignment

class Command(BaseCommand):
    @transaction.atomic
    def handle(self, **options):
        root = settings.BASE_DIR.parent
        def read(path):
            return json.loads((root/path).read_text(encoding='utf-8'))
        tenants = read('database/seed/tenants.json')
        values = {}
        for path in ['wazuh/event','ai-agent/summary','shuffle/result']:
            part = read('security/'+path+'.json')
            if part.pop('event_id') != 1002:
                raise CommandError('사건 번호가 서로 다릅니다.')
            values.update(part)
        for eid, key in [(1002,'A'),(1003,'B'),(1004,'A')]:
            fields = dict(values, tenant_id=tenants[key])
            if eid == 1004:
                fields['ai_summary'] = None
            Sample.objects.update_or_create(event_id=eid, defaults=fields)
        group = Group.objects.get_or_create(name='SOC')[0]
        for name in ['lab_soc','lab_staff']:
            user, new = User.objects.get_or_create(username=name)
            if new:
                password = secrets.token_urlsafe(12)
                user.set_password(password)
                user.save()
                self.stdout.write(f'{name}  {password}')
            if name == 'lab_soc':
                user.groups.add(group)
                Assignment.objects.update_or_create(analyst=user, defaults={'tenant_id':tenants['A']})
