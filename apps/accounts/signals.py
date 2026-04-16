from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType


ROLE_PERMS = {
    "Admin": {
        "content.page": ["add", "change", "delete", "view"],
        "content.post": ["add", "change", "delete", "view"],
        "media_library.mediaitem": ["add", "change", "delete", "view"],
        "auth.user": ["add", "change", "delete", "view"],
    },
    "Editor": {
        "content.page": ["add", "change", "delete", "view"],
        "content.post": ["add", "change", "delete", "view"],
        "media_library.mediaitem": ["add", "change", "delete", "view"],
    },
    "Author": {
        "content.post": ["add", "change", "view"],
        "media_library.mediaitem": ["add", "change", "view"],
    },
}


def _get_permission(model_label: str, action: str) -> Permission | None:
    app_label, model = model_label.split(".")
    try:
        ct = ContentType.objects.get(app_label=app_label, model=model)
    except ContentType.DoesNotExist:
        return None
    codename = f"{action}_{model}"
    return Permission.objects.filter(content_type=ct, codename=codename).first()


def seed_roles(sender, **kwargs):
    for role, perms_map in ROLE_PERMS.items():
        group, _ = Group.objects.get_or_create(name=role)
        perms = []
        for model_label, actions in perms_map.items():
            for action in actions:
                perm = _get_permission(model_label, action)
                if perm is not None:
                    perms.append(perm)
        group.permissions.set(perms)
