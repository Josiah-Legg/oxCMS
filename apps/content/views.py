from django.views.generic import DetailView, ListView

from .models import Page, Post


class HomeView(ListView):
    template_name = "theme/home.html"
    context_object_name = "posts"
    paginate_by = 5

    def get_queryset(self):
        return Post.published.all()[:10]


class PostListView(ListView):
    template_name = "theme/post_list.html"
    context_object_name = "posts"
    paginate_by = 10

    def get_queryset(self):
        return Post.published.all()


class PostDetailView(DetailView):
    template_name = "theme/post_detail.html"
    context_object_name = "post"

    def get_queryset(self):
        return Post.published.all()


class PageDetailView(DetailView):
    template_name = "theme/page.html"
    context_object_name = "page"

    def get_queryset(self):
        return Page.published.all()
