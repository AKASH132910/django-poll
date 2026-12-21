from django.shortcuts import render, get_object_or_404,redirect

from .forms import SignUpForm, QuestionForm, ChoiceForm

from django.contrib.auth.forms import AuthenticationForm

from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required, permission_required

from django.http import HttpResponse

from .models import Question,Choice

from django.utils import timezone

from django.template import loader

from django.db import models




def signup_view(request):
    form = SignUpForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save()
        login(request, user)
        return redirect("voters:question_list")
    return render(request, "signup.html", {"form": form})

def login_view(request):
    form = AuthenticationForm(data=request.POST or None)
    if request.method == 'POST' and form.is_valid():
        login(request, form.get_user())
        return redirect(request.GET.get("next") or "voters:question_list")
    return render(request, "login.html", {"form": form})


def logout_view(request):
    if request.method == "POST":
        logout(request)
    return redirect("voters:login")


@login_required
@permission_required('voters.view_question', raise_exception=True)
def index(request):
    latest_question_list = Question.objects.order_by('-pub_date')[:5]
    # combined  = ', '.join([q.question_text for q in latest_question_list])
    # return HttpResponse(f"the questions are: {combined}")
    template = loader.get_template('index.html')
    context = {
        'latest_question_list': latest_question_list,
        
    }
    return HttpResponse(render(request, 'index.html', context))

    # return render(request, 'index.html')
     
@login_required
def detail(request,question_id):
    question =get_object_or_404(Question,pk=question_id)
    return render(request, 'detail.html', {'question':question})
    
    
    
    
    # if Question is None:
    #     return HttpResponse(f"the question with id {question_id} does not exist")
    # else:
    #     return HttpResponse(f"you are looking at question name {question.question_text}")

@login_required
def results(request, question_id):
     question =get_object_or_404(Question,pk=question_id)
     choices = question.choice_set.all()
     return render(request, 'results.html', {'question': question.question_text, 'choices': choices})


@login_required
def vote(request, question_id):
    return HttpResponse(f"you are voting on question {question_id}")


@login_required
def question_list(request):
    questions = Question.objects.select_related("created_by").order_by("-pub_date")
    return render(request, "question_list.html", {"questions": questions})