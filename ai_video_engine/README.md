python -m venv venv
.\venv\Scripts\activate

pip install -r requirements.txt

pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121

python -c "import torch; print('🚀 GPU Connected:', torch.cuda.is_available())"



🛑 IMPORTANT: First Generation Note
The first time you click "Generate Video", the system will download the 5.1GB AI Weights (Stable Video Diffusion/AnimateDiff) from Hugging Face.

Time: 5–20 minutes depending on internet.

Files: It will download the UNet (2.82GB), VAE (167MB), and Text Encoder (681MB).

Storage: Ensure you have 10GB+ free space on your drive.

Progress: Look at your terminal! If you see █████, it's working. Do NOT close the terminal.