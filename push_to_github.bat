@echo off
echo Pushing Bus Ticket Booking project to GitHub...

cd /d c:\Bus-tickeet-booking

echo Adding remote repository...
git remote add origin https://github.com/anusha221022/Bus-Ticket-Booking-Analysis.git

echo Setting main branch...
git branch -M main

echo Pushing to GitHub...
git push -u origin main

echo.
echo If you get authentication errors, you may need to:
echo 1. Sign in to GitHub using GitHub CLI: gh auth login
echo 2. Or use a Personal Access Token
echo 3. Or set up SSH keys for GitHub
echo.
echo For more information, visit: https://docs.github.com/en/authentication
pause