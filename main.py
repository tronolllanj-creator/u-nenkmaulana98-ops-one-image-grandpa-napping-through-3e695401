import os
import shutil
import sys

def main():
    # Determine source path with fallback
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "picture.png")
    if not os.path.exists(src):
        src = "picture.png"
    
    # Determine output directory
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    
    # Best-effort mirror copy to /output if different
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            shutil.copyfile(src, "/output/entry.png")
        except Exception:
            pass
            
    # Validate size
    size = os.path.getsize(dst)
    if not (0 < size <= 1048576):
        raise ValueError("Invalid file size")
        
    print(f"Successfully generated entry.png with size {size} bytes at {dst}")
    print(size)

if __name__ == "__main__":
    main()
