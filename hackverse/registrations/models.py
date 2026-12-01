from django.db import models

class Registration(models.Model):
    team_name = models.CharField(max_length=100)
    project_domain = models.CharField(max_length=200)
    abstract_link = models.URLField()

    leader_name = models.CharField(max_length=100)
    leader_email = models.EmailField()
    leader_id = models.CharField(max_length=50)
    leader_phone = models.CharField(max_length=15)

    member1_name = models.CharField(max_length=100)
    member1_email = models.EmailField()
    member1_id = models.CharField(max_length=50)

    member2_name = models.CharField(max_length=100, blank=True)
    member2_email = models.EmailField(blank=True)
    member2_id = models.CharField(max_length=50, blank=True)

    member3_name = models.CharField(max_length=100, blank=True)
    member3_email = models.EmailField(blank=True)
    member3_id = models.CharField(max_length=50, blank=True)

    registered_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.team_name
