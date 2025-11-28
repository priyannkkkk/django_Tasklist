from django.shortcuts import render
from .forms import ShadowForm
from .utils import generate_shadow_sentence

def home(request):
    output = ""

    if request.method == "POST":
        form = ShadowForm(request.POST)
        if form.is_valid():
            sentence = form.cleaned_data['sentence']
            output = generate_shadow_sentence(sentence)
    else:
        form = ShadowForm()

    return render(request, "home.html", {'form': form, 'output': output})
