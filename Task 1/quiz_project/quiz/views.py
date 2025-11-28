from django.shortcuts import render

# Create your views here.
from .models import Question, Option
from django.shortcuts import redirect


def home(request):
    return render(request, "quiz/index.html")


def take_quiz(request):
    questions = Question.objects.prefetch_related('options')
    return render(request, "quiz/quiz.html", {"questions": questions})


def submit_quiz(request):
    if request.method != "POST":
        return redirect("take_quiz")

    right = 0
    wrong = 0

    for question in Question.objects.all():
        selected_option = request.POST.get(str(question.id))

        if selected_option:
            option = Option.objects.get(id=selected_option)
            if option.is_correct:
                right += 1
            else:
                wrong += 1
        else:
            wrong += 1  # if skipped

    return render(request, "quiz/result.html", {
        "right": right,
        "wrong": wrong,
        "total": Question.objects.count()
    })
