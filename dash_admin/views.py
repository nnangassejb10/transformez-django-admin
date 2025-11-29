from django.shortcuts import render


def dashboard(request, *args, **kwargs):

    """Render the dashboard page."""
    return render(request, 'index.html')
