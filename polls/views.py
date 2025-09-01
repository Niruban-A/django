from django.shortcuts import render,get_object_or_404
from django.http import HttpResponse,Http404
from django.template import loader
from .models import Question

def home(request):
    latest_question=Question.objects.order_by("date")[:5]
    context={
        "latest_question":latest_question
    }
    return render(request,"polls/index.html/",context)
    
def detail (request ,question_id):
    question=get_object_or_404(Question,pk=question_id)
    return render(request,"polls/detail.html",{"question":question})

def results(request,question_id):
    return HttpResponse("you are looking at the results of questions %s"%question_id)

def votes(request,question_id):
    return HttpResponse("you are voting at question %s"%question_id)
    # Create your views here.
