# 03 백엔드 B · SD-S04-E01 · 요청마다 사건과 고객을 함께 검사
from django.shortcuts import get_object_or_404
from django.http import Http404
from .models import Event

def fetch_event(tenant, event_id):
    if not 0 < event_id < 2**63:
        raise Http404
    return get_object_or_404(Event, tenant_id=tenant, event_id=event_id)
