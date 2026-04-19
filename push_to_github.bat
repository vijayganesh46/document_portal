@echo off
echo ==============================================
echo Uploading Document Portal to GitHub...
echo ==============================================

echo [1/6] Initializing Git repository...
git init

echo [2/6] Staging files...
git add .

echo [3/6] Committing files...
git commit -m "Initial SDK and App setup"

echo [4/6] Setting main branch...
git branch -M main

echo [5/6] Adding remote origin...
git remote add origin https://github.com/vijayganesh46/document_portal.git

echo [6/6] Pushing to GitHub...
git push -u origin main

echo ==============================================
echo Process Complete!
echo If you see no errors above, the code was successfully uploaded to:
echo https://github.com/vijayganesh46/document_portal
echo ==============================================
pause
