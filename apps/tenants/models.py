from django.db import models

from django_tenants.models import DomainMixin
from tenant_users.tenants.models import TenantBase, UserProfile


class User(UserProfile):
    pass


class Tenant(TenantBase):
    name = models.CharField(max_length=100)

    auto_create_schema = True


class Domain(DomainMixin):
    pass
