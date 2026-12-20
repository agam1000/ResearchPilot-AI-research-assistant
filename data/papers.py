import subprocess
import sys

try:
    import kagglehub
except ImportError:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "kagglehub"])
    import kagglehub

path = kagglehub.dataset_download(
    "sumitm004/arxiv-scientific-research-papers-dataset",
    output_dir="/Users/agamjain/Documents/vs_code/projects/ResearchPilot-AI-research-assistant/data/papers"
)

print("Path to dataset files:", path)