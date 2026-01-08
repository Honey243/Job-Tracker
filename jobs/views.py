from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.contrib import messages
from .models import Job
from rest_framework import viewsets, permissions
from .serializers import JobSerializer
from datetime import date

@login_required(login_url='login')
def dashboard(request):
    job_list = Job.objects.filter(user=request.user).order_by('deadline')

    for job in job_list:
        if job.deadline:
            days_left = (job.deadline - date.today()).days
            if days_left < 0:
                job.deadline_status = "overdue"
                job.deadline_text = "Overdue"
            elif days_left == 0:
                job.deadline_status = "today"
                job.deadline_text = "Today"
            elif days_left <= 3:
                job.deadline_status = "soon"
                job.deadline_text = f"{days_left} days left"
            else:
                job.deadline_status = "safe"
                job.deadline_text = f"{days_left} days left"
        else:
            job.deadline_status = "none"
            job.deadline_text = "—"

    paginator = Paginator(job_list, 5)
    page_number = request.GET.get('page')
    jobs = paginator.get_page(page_number)

    return render(request, 'jobs/dashboard.html', {'jobs': jobs})
@login_required
def add_job(request):
    if request.method == "POST":
        deadline = request.POST.get('deadline')
        if not deadline:
            deadline = None
        Job.objects.create(
            user=request.user,
            company=request.POST['company'],
            role=request.POST['role'],
            status=request.POST['status'],
            deadline=deadline
        )
        messages.success(request, "Job added successfully.")
        return redirect('dashboard')

    return render(request, 'jobs/add_job.html')

@login_required
def edit_job(request, pk):
    job = get_object_or_404(Job, pk=pk, user=request.user)

    if request.method == "POST":
        job.company = request.POST['company']
        job.role = request.POST['role']
        job.status = request.POST['status']
        job.deadline = request.POST['deadline']
        job.save()

        messages.success(request, "Job updated successfully.")
        return redirect('dashboard')

    return render(request, 'jobs/edit_job.html', {'job': job})


@login_required
def delete_job(request, pk):
    job = get_object_or_404(Job, pk=pk, user=request.user)

    if request.method == "POST":
        job.delete()
        messages.success(request, "Job deleted successfully.")

    return redirect('dashboard')



class JobViewSet(viewsets.ModelViewSet):
    serializer_class = JobSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Job.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
