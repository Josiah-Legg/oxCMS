from .models import Page


def site_nav(request):
    pages = Page.published.filter(show_in_nav=True).order_by("nav_order", "title")
    return {"nav_pages": pages}
