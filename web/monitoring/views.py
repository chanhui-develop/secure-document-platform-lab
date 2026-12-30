from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_GET
from django.views.decorators.cache import never_cache
from django.shortcuts import render
from accounts.permissions import assigned_tenant
from .queries import fetch_event

@never_cache
@login_required
@require_GET
def detail(request, event_id):
    event = fetch_event(assigned_tenant(request.user), event_id)
    return render(request,'monitoring/detail.html',{'event':event})
