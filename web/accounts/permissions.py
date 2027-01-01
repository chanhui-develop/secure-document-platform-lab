# 02 백엔드 A · URL이나 사용자 입력으로 고객을 선택하지 않는다.
from django.core.exceptions import PermissionDenied
from monitoring.models import Assignment

def assigned_tenant(user):
    if user.is_authenticated and user.is_active and user.groups.filter(name='SOC').exists():
        tenant = Assignment.objects.filter(analyst=user).values_list('tenant_id', flat=True).first()
        if tenant:
            return tenant
    raise PermissionDenied
