from django.shortcuts import render, redirect , get_object_or_404
from django.contrib.auth import authenticate, login , logout
from .forms import RegistrationForm , ArticleForm
from django.contrib.auth.decorators import login_required
from .models import Article, Tag

def home(request):

    articles = Article.objects.all().order_by("-created_at")

    return render(
        request,
        "blog/home.html",
        {
            "articles": articles
        }
    )


def register(request):

    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":
        form = RegistrationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = RegistrationForm()

    return render(request, "blog/register.html", {"form": form})


def login_view(request):

    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("dashboard")

        else:
            return render(
                request,
                "blog/login.html",
                {"error": "Invalid username or password"}
            )

    return render(request, "blog/login.html")

def logout_view(request):
    logout(request)
    return redirect("home")


@login_required
def dashboard(request):
    return render(request, "blog/dashboard.html")


@login_required
def create_article(request):

    if request.method == "POST":

        form = ArticleForm(request.POST)

        if form.is_valid():

            article = form.save(commit=False)
            article.author = request.user
            article.save()

            tag_names = request.POST.getlist("tags")
            print("CREATE TAGS RECEIVED:", tag_names)

            

            for tag_name in tag_names:

                tag, created = Tag.objects.get_or_create(
                    name=tag_name
                )

                article.tags.add(tag)

            return redirect("my_articles")

    else:
        form = ArticleForm()

    return render(
        request,
        "blog/create_article.html",
        {"form": form},
    )



@login_required
def my_articles(request):
    articles = Article.objects.filter(author=request.user)

    return render(
        request,
        "blog/my_articles.html",
        {"articles": articles}
    )


@login_required
def edit_article(request, article_id):

    article = get_object_or_404(
        Article,
        id=article_id,
        author=request.user
    )

    if request.method == "POST":

        form = ArticleForm(
            request.POST,
            instance=article
        )

        if form.is_valid():

            article = form.save(commit=False)
            article.author = request.user
            article.save()

            # Get tags sent by JavaScript
            tag_names = request.POST.getlist("tags")

            print("TAGS RECEIVED:", tag_names)

            # Remove old tag relationships
            article.tags.clear()

            # Add current tags
            for tag_name in tag_names:

                tag, created = Tag.objects.get_or_create(
                    name=tag_name
                )

                article.tags.add(tag)

            return redirect("my_articles")

    else:

        form = ArticleForm(instance=article)

    return render(
        request,
        "blog/edit_article.html",
        {"form": form, "article": article}
    )




@login_required
def delete_article(request, pk):

    article = get_object_or_404(
        Article,
        pk=pk,
        author=request.user
    )

    if request.method == "POST":
        article.delete()
        return redirect("dashboard")

    return render(
        request,
        "blog/delete_article.html",
        {
            "article": article
        }
    )