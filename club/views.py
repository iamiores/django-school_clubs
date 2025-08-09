from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from .models import Club, Student, Meeting, ActivityLog
from .forms import JoinClubForm, ActivityLogForm

def register(request):
    if request.method == "POST":  # користувач відправив форму
        form = UserCreationForm(request.POST)
        if form.is_valid():  # якщо все ок то на головну сторінку
            user = form.save()
            Student.objects.create(
                user=user,
                first_name='',
                last_name='',
                classroom='',
            )
            login(request, user)
            return redirect('home')
    else: # форма не відправлена/некоректна
        form = UserCreationForm()
    return render(request, "club/register.html", {'form': form})


def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, "club/login.html", {"form": form})


def logout_view(request):
    logout(request)
    return redirect('login')


@login_required
def home(request):
    clubs = Club.objects.all()
    try:
        student = request.user.student_profile
        user_clubs = student.clubs.all()  
    except Student.DoesNotExist:
        user_clubs = Club.objects.none()  

    return render(request, 'club/home.html', {
        'clubs': clubs,
        'user_clubs': user_clubs
    })



@login_required
def join_club(request, club_id):
    club = get_object_or_404(Club, id=club_id)
    
    if request.method == "POST":
        form = JoinClubForm(request.POST)
        if form.is_valid():
            
            student, created = Student.objects.get_or_create(user=request.user)
            student.first_name = form.cleaned_data['first_name']
            student.last_name = form.cleaned_data['last_name']
            student.classroom = form.cleaned_data['classroom']
            student.save()

            student.clubs.add(club)
            return redirect('home')
    else:
        form = JoinClubForm()
    
    return render(request, "club/join_club.html", {'club': club, 'form': form})

@login_required
def profile(request, user_id):
    if request.user.id != user_id:
        return redirect('home')
    try:
        student = request.user.student_profile  # отримуємо профіль студента
    except Student.DoesNotExist:
        student = None
        return redirect('home')
    
    if student:  # якщо профіль існує, дістаємо зустрічі та активності 
        meetings = Meeting.objects.filter(club__in=student.clubs.all()).order_by('date')
        activities = ActivityLog.objects.filter(student=student)
    else:
        meetings = []
        activities = []

    return render(request, 'club/profile.html', {'student': student, 'meetings': meetings, 'activities': activities})

@login_required
def create_meeting(request):
    student = request.user.student_profile
    clubs = student.clubs.all()  # дістаємо клуби, до яких належить студент

    if request.method == 'POST':
        club_id = request.POST.get('club')
        date = request.POST.get('date')
        start_time = request.POST.get('start_time')
        end_time = request.POST.get('end_time')
        location = request.POST.get('location')

        if club_id:
            try: 
                club = Club.objects.get(id=club_id)
                meeting = Meeting.objects.create(
                    club=club,
                    date=date,
                    start_time=start_time,
                    end_time=end_time,
                    location=location
                )
                return redirect('profile', user_id=request.user.id)
            except Club.DoesNotExist:
                return redirect('home')

    return render(request, 'club/create_meeting.html', {'clubs': clubs})


@login_required
def create_activity(request, meeting_id):
    meeting = get_object_or_404(Meeting, id=meeting_id)
    student = request.user.student_profile

    if request.method == 'POST':
        form = ActivityLogForm(request.POST)
        if form.is_valid():
            activity = form.save(commit=False)
            activity.meeting = meeting
            activity.student = student
            activity.save()
            return redirect('profile', user_id=request.user.id)
    else:
        form = ActivityLogForm()

    return render(request, 'club/create_activity.html', {'form': form, 'meeting': meeting}) 