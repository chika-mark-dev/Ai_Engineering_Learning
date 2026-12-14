import shutil
import sys

print("Python:", sys.version.split()[0])

for pkg in ["numpy", "matplotlib", "torch"]:
    try:
        mod = __import__(pkg)
        print(f"{pkg}: OK ({mod.__version__})")
    except ImportError:
        print(f"{pkg}: MISSING")

try:
    import torch
    print("CUDA available:", torch.cuda.is_available(), "(False is expected on your machine)")
except ImportError:
    pass

for tool in ["node", "pnpm", "rustc", "cargo", "julia", "git"]:
    print(f"{tool}: {'OK' if shutil.which(tool) else 'MISSING'}")
