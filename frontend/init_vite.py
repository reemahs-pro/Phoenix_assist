import os
import shutil
import subprocess

def main():
    base_dir = r"c:\Users\DELL\Desktop\my assist\Phoenix-AI\frontend"
    os.chdir(base_dir)
    
    src_dir = os.path.join(base_dir, "src")
    src_bak = os.path.join(base_dir, "src_bak")
    
    # 1. Backup user's src folder
    if os.path.exists(src_dir):
        if os.path.exists(src_bak):
            shutil.rmtree(src_bak)
        os.rename(src_dir, src_bak)
        
    print("Initializing Vite...")
    # 2. Run create-vite
    subprocess.run("npx -y create-vite@latest init_app --template react", shell=True, check=True)
    
    init_app_dir = os.path.join(base_dir, "init_app")
    
    # 3. Move all contents from init_app to frontend
    for item in os.listdir(init_app_dir):
        s = os.path.join(init_app_dir, item)
        d = os.path.join(base_dir, item)
        if os.path.exists(d):
            if os.path.isdir(d):
                shutil.rmtree(d)
            else:
                os.remove(d)
        shutil.move(s, d)
        
    shutil.rmtree(init_app_dir)
    
    # 4. Restore user's specific files to src
    user_app = os.path.join(src_bak, "App.jsx")
    if os.path.exists(user_app):
        shutil.copy(user_app, os.path.join(src_dir, "App.jsx"))
        
    user_css = os.path.join(src_bak, "index.css")
    if os.path.exists(user_css):
        shutil.copy(user_css, os.path.join(src_dir, "index.css"))
        
    # Remove backup
    shutil.rmtree(src_bak)
    
    print("Running npm install...")
    subprocess.run("npm install", shell=True, check=True)
    print("Done!")

if __name__ == "__main__":
    main()
