from django.urls import reverse_lazy

from blog.models import BlogPost
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.views.generic import DetailView, ListView

# Create your views here.

class BlogPostCreateView(CreateView):
    model = BlogPost
    fields = ['title', 'content', 'preview', 'is_posted']
    template_name = 'blog/blogpost_form.html'
    success_url = reverse_lazy('blogpost_list')

class BlogPostDetailView(DetailView):
    model = BlogPost
    template_name = 'blog/blogpost_detail.html'
    context_object_name = 'blogposts'

    def get_object(self, queryset=None):
        blogpost_object = super().get_object(queryset)

        blogpost_object.view_count += 1
        blogpost_object.save()

        return blogpost_object

class BlogPostListView(ListView):
    model = BlogPost
    template_name = 'blog/blogpost_list.html'
    context_object_name = 'blogposts'

    def get_queryset(self):
        return super().get_queryset().filter(is_posted=True)

class BlogPostUpdateView(UpdateView):
    model = BlogPost
    fields = ['title', 'content', 'preview', 'is_posted']
    template_name = 'blog/blogpost_form.html'

    def get_success_url(self):
        return reverse_lazy('blogpost_detail', kwargs={'pk': self.object.pk})

class BlogPostDeleteView(DeleteView):
    model = BlogPost
    template_name = 'blog/blogpost_confirm_delete.html'
    success_url = reverse_lazy('blogpost_list')
