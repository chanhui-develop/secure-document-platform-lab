"""03 · 실습 전용 원본과 조회 뷰. 운영 고객 DB와 연결하지 않는다."""
from django.db import models
from django.contrib.auth.models import User

class Assignment(models.Model):
    analyst = models.OneToOneField(User, on_delete=models.CASCADE)
    tenant_id = models.UUIDField()

class Fields(models.Model):
    event_id = models.BigIntegerField(primary_key=True)
    tenant_id = models.UUIDField()
    created_at = models.DateTimeField()
    alias = models.CharField(max_length=50)
    event_type = models.CharField(max_length=40)
    risk_level = models.CharField(max_length=12)
    response_status = models.CharField(max_length=24)
    restricted_until = models.DateTimeField(null=True)
    ai_summary = models.CharField(max_length=500, null=True)

    class Meta:
        abstract = True

class Sample(Fields):
    class Meta:
        db_table = 'lab_sample'

class Event(Fields):
    class Meta:
        managed = False
        db_table = 'v_event'
