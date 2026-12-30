from django.test import TestCase
from django.core.management import call_command
from django.contrib.auth.models import User
from django.core.exceptions import PermissionDenied
from django.template.loader import render_to_string
from django.conf import settings
from io import StringIO
from accounts.permissions import assigned_tenant
from .queries import fetch_event
from .models import Sample
from django.http import Http404

class Lab(TestCase):
    url = '/soc/events/1002'

    @classmethod
    def setUpTestData(cls):
        call_command('seed_lab', stdout=StringIO())
        cls.user = User.objects.get(username='lab_soc')
        cls.staff = User.objects.get(username='lab_staff')
        cls.event = Sample.objects.get(pk=1002)

    def test_ui(self):
        self.event.event_type = "MASS_DOWNLOAD"
        self.event.risk_level = "HIGH"
        html = render_to_string('monitoring/detail.html', {'event':self.event})
        for label in ['U-02','읽기 전용','대량 다운로드','높음']:
            self.assertIn(label,html)

    def test_auth(self):
        self.assertEqual(assigned_tenant(self.user),self.event.tenant_id)
        with self.assertRaises(PermissionDenied):
            assigned_tenant(self.staff)

    def test_query(self):
        tenant = self.event.tenant_id
        self.assertEqual(fetch_event(tenant,1002).alias,'U-02')
        with self.assertRaises(Http404):
            fetch_event(tenant,1003)

    def test_signal(self):
        self.assertEqual(self.event.risk_level,'HIGH')
        self.assertIn('급증',self.event.ai_summary)

    def test_response(self):
        self.assertEqual(self.event.response_status,'TEMP_BLOCKED')
        self.assertEqual((self.event.restricted_until-self.event.created_at).total_seconds(),600)

    def test_infra(self):
        self.assertTrue((settings.BASE_DIR.parent/'infra/docker/compose.yaml').is_file())
        self.assertNotIn('*', settings.ALLOWED_HOSTS)

    def test_integration(self):
        self.assertEqual(self.client.get(self.url).status_code,302)
        self.client.force_login(self.staff)
        self.assertEqual(self.client.get(self.url).status_code,403)
        self.client.force_login(self.user)
        self.assertContains(self.client.get(self.url),'U-02')
        self.assertContains(self.client.get('/soc/events/1004'),'분석 대기')
        self.assertEqual(self.client.get('/soc/events/1003').status_code,404)
        self.assertEqual(self.client.post(self.url).status_code,405)
