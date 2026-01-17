import torch
from diffusers import DiffusionPipeline, DPMSolverMultistepScheduler
from diffusers.utils import export_to_video
import os
from django.conf import settings

def generate_ai_video(prompt, video_id):
    # 1. Load the Model
    pipe = DiffusionPipeline.from_pretrained(
        "damo-vilab/text-to-video-ms-1.7b", 
        torch_dtype=torch.float16, 
        variant="fp16"
    )
    pipe.scheduler = DPMSolverMultistepScheduler.from_config(pipe.scheduler.config)
    
    # 2. GPU Optimizations
    pipe.enable_model_cpu_offload() 
    pipe.vae.enable_slicing()

    # 3. Aggressive Quality Control (HD Focus)
    negative_prompt = (
        "blurry, distorted, low quality, grainy, flickering, "
        "deformed face, melted eyes, bad anatomy, text, watermark, "
        "low resolution, out of focus, shaky"
    )

    # 4. Generate Frames
    # Removed the 'callback' arguments that caused the crash. 
    # The progress bar on your website will still work using the JS timer!
    video_frames = pipe(
        prompt, 
        negative_prompt=negative_prompt,
        num_inference_steps=50,    # Max detail
        num_frames=40,             # 5 seconds
        guidance_scale=15.0        # High adherence to prompt
    ).frames[0]

    # 5. Directory Safety Check
    export_dir = os.path.join(settings.MEDIA_ROOT, 'exported_videos')
    if not os.path.exists(export_dir):
        os.makedirs(export_dir)

    # 6. Saving the Video
    filename = f"video_{video_id}.mp4"
    output_path = os.path.join(export_dir, filename)
    
    # Exporting at 8fps to make 40 frames last 5 seconds
    video_path = export_to_video(video_frames, output_video_path=output_path, fps=8)
    
    return f"exported_videos/{filename}"