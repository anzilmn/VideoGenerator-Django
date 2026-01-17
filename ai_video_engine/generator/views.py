from django.shortcuts import render, redirect
from .models import VideoProject
from .utils import generate_ai_video # This is the AI function we wrote earlier

def video_dashboard(request):
    if request.method == "POST":
        user_prompt = request.POST.get('prompt')
        
        # 1. Create a placeholder in the database
        project = VideoProject.objects.create(prompt=user_prompt)
        
        # 2. Run the AI Engine (This will take a minute!)
        # The 'utils' function will save the file to media/exported_videos/
        video_rel_path = generate_ai_video(user_prompt, project.id)
        
        # 3. Update the database with the actual file path
        project.video_file = video_rel_path
        project.save()
        
        return redirect('video_dashboard')

    # Get all generated videos to show on the page
    projects = VideoProject.objects.all().order_by('-created_at')
    return render(request, 'generator/index.html', {'projects': projects})