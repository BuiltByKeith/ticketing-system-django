from django.db import models

class TimeStampedModel(models.Model):
    # Abstract model - not a real table, just a reusable base class
    # Any model that extends this automatically gets created_at and update_at column
    # = just like how Laravel use (HasTimestamps)
    
    create_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        abstract = True # <- tells Django: don't create a table for 
        
        
# Usage in any app:
# from core.models import TimeStampedModel
# class Ticket(TimeStampedModel):   ← automatically has created_at, updated_at
#     title = models.CharField(...)
