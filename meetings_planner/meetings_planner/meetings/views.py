from .models import Room,Meeting  
from django.shortcuts import render,get_object_or_404, redirect
from django.http import HttpResponse
from .models import Meeting
from django.urls import reverse


from .forms import MeetingForm

# def room_list_view(request):
    # Récupérer toutes les instances de Room
    # rooms = Room.objects.all()
    
    # Passer les rooms au template
    # return render(request, 'room_list.html', {'rooms': rooms})
    

# def meetings_list_view(request):
#     meetings = Meeting.objects.all()  # Récupère toutes les réunions
#     return render(request, 'meetings.html', {'meetings': meetings})

def meetings_list_view(request):
    meetings = Meeting.objects.all()  # Get all meetings
    return render(request, 'meetings.html', {'meetings': meetings, })
    
# def detail(request, id):
#   meeting = Meeting.objects.get(pk=id)
#   return render(request, "details.html", {"meeting": meeting})
def detail(request, id):
    meeting = get_object_or_404(Meeting, id=id)  # Correct model name and function
    return render(request, "details.html", {"m": meeting})



def room_detail(request, id):
    room = get_object_or_404(Room, id=id)  # Get the room selon ID
    return render(request, "rooms.html", {"room": room})  

def delete_meeting(request, id):
    meeting = get_object_or_404(Meeting, id=id) 
    if request.method == "POST":
        meeting.delete()  
        return redirect('meetings_list_view')  
    return render(request, 'confirm_delete.html', {'meeting': meeting})  
 
def add_meeting(request):
    form = MeetingForm(request.POST)

    if request.method == "POST":
        if form.is_valid():
            form.save() 
            return redirect('meetings_list_view')  # Redirige lel page
        form = MeetingForm()

    return render(request, 'new.html', {'form': form})

def update_meeting(request, id):
    meeting = get_object_or_404(Meeting, id=id)  # Récupérer la réunion par ID

    if request.method == "POST":
        form = MeetingForm(request.POST, instance=meeting)  
        if form.is_valid():
            form.save()  
            return redirect('meetings_list_view') 
    else:
        form = MeetingForm(instance=meeting)  

    return render(request, 'update_meeting.html', {'form': form})  # Rendre le template