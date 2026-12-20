from django.shortcuts import render
from django.shortcuts import render, get_object_or_404

from django.http import HttpResponse

from .models import Question,Choice

from django.template import loader

from django.db import models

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
     

def detail(request,question_id):
    question =get_object_or_404(Question,pk=question_id)
    return render(request, 'detail.html', {'question':question})
    
    
    
    
    # if Question is None:
    #     return HttpResponse(f"the question with id {question_id} does not exist")
    # else:
    #     return HttpResponse(f"you are looking at question name {question.question_text}")


def results(request, question_id):
     question =get_object_or_404(Question,pk=question_id)
     choices = question.choice_set.all()
     return render(request, 'result.html', {'question': question, 'choices': choices})


def vote(request, question_id):
    return HttpResponse(f"you are voting on question {question_id}")
  