from django.db import models

# Create your models here.


class Question(models.Model):
    question_text = models.CharField(max_length=200)
    pub_date = models.DateTimeField("data published")
    
    # def __init__(self, question_text, pub_date):
    #     self.question_text = question_text
    #     self.pub_date = pub_date
    
    def _str_(self):
        return self.question_text
        
    
    
class Choice(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    choice_text = models.CharField(max_length=200)
    voters = models.IntegerField(default=0)
    
    def _str_(self):
        return self.choice_text
