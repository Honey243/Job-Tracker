from celery import shared_task
from django.core.mail import send_mail
from datetime import date, timedelta
from .models import Job

@shared_task
def send_deadline_reminders():
    print("Tast Started")
    upcoming = date.today() + timedelta(days=1)
    jobs = Job.objects.filter(deadline=upcoming)

    for job in jobs:
        send_mail(
            "Job Deadline Reminder",
            f"Reminder: {job.role} at {job.company} deadline is tomorrow",
            "noreply@jobtracker.com",
            [job.user.email]
        )
