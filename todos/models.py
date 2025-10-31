from django.db import models #creates models

class Todo(models.Model): # declared as a child of Models so it becomes a model
    title = models.CharField(max_length=200) #field declaration
    body = models.TextField()

    def __str__(self): # provides human-readable name for each future instance
        return self.title