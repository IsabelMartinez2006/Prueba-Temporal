import os 
import subprocess
import time
import webbrowser
#import requests
import winreg
git_dir = r"C:\Users\Hp\Documents\Practica-redes"

repos = [
    name for name in os.listdir(git_dir)
    if os.path.isdir(os.path.join(git_dir, name)) and
    os.path.exists(os.path.join(git_dir, name, ".git"))
]

#imprime en pantalla los repositorios encontrados
if repos:
    print("Found the following GitHub repositorio:")
    for idx, repo in enumerate(repos, 1):
        print(f"{idx}, {repo}")
else:
    print("No GitHub repositories found in C:\Users\Hp\Documents\Practica-redes ")

    print("Please provide a GitHub repository URL ")
    