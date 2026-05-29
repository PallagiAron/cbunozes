@echo off
REM Csomagolja az alkalmazást egy futtatható exe-be PyInstaller segítségével.
REM Előfeltétel: telepített pyinstaller.
pyinstaller --onefile --name project_tracker main.py
