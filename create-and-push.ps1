# Script to create GitHub repository and push code

Write-Host "==========================================" -ForegroundColor Cyan
Write-Host "Create GitHub Repository and Push" -ForegroundColor Cyan
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host ""

$username = "abhishek-donekal"
$repoName = "miami-housing-ml-analysis"
$repoUrl = "https://github.com/$username/$repoName.git"

Write-Host "Repository will be: $repoUrl" -ForegroundColor Yellow
Write-Host ""

# Check if GitHub CLI is available
$ghAvailable = Get-Command gh -ErrorAction SilentlyContinue

if ($ghAvailable) {
    Write-Host "[INFO] GitHub CLI detected. Creating repository..." -ForegroundColor Green
    
    # Create repository using GitHub CLI
    gh repo create $repoName --public --source=. --remote=origin --push
    
    if ($LASTEXITCODE -eq 0) {
        Write-Host ""
        Write-Host "==========================================" -ForegroundColor Green
        Write-Host "[SUCCESS] Repository created and pushed!" -ForegroundColor Green
        Write-Host "==========================================" -ForegroundColor Green
        Write-Host ""
        Write-Host "View your repository at:" -ForegroundColor Cyan
        Write-Host "https://github.com/$username/$repoName" -ForegroundColor Yellow
        exit 0
    }
} else {
    Write-Host "[INFO] GitHub CLI not found. Manual setup required." -ForegroundColor Yellow
}

Write-Host ""
Write-Host "==========================================" -ForegroundColor Yellow
Write-Host "MANUAL SETUP REQUIRED" -ForegroundColor Yellow
Write-Host "==========================================" -ForegroundColor Yellow
Write-Host ""
Write-Host "Step 1: Create repository on GitHub" -ForegroundColor Cyan
Write-Host "  1. Go to: https://github.com/new" -ForegroundColor White
Write-Host "  2. Repository name: $repoName" -ForegroundColor White
Write-Host "  3. Description: Predictive analysis of Miami housing prices using multiple ML models" -ForegroundColor White
Write-Host "  4. Choose Public or Private" -ForegroundColor White
Write-Host "  5. DO NOT check 'Add a README file'" -ForegroundColor White
Write-Host "  6. DO NOT check 'Add .gitignore'" -ForegroundColor White
Write-Host "  7. DO NOT check 'Choose a license'" -ForegroundColor White
Write-Host "  8. Click 'Create repository'" -ForegroundColor White
Write-Host ""
Write-Host "Step 2: After creating, press Enter to push the code..." -ForegroundColor Cyan
Read-Host "Press Enter when repository is created"

# Remove existing remote if any
git remote remove origin 2>$null

# Add remote
git remote add origin $repoUrl

if ($LASTEXITCODE -ne 0) {
    Write-Host "[ERROR] Failed to add remote" -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "Pushing to GitHub..." -ForegroundColor Yellow
git push -u origin main

if ($LASTEXITCODE -eq 0) {
    Write-Host ""
    Write-Host "==========================================" -ForegroundColor Green
    Write-Host "[SUCCESS] Code pushed to GitHub!" -ForegroundColor Green
    Write-Host "==========================================" -ForegroundColor Green
    Write-Host ""
    Write-Host "View your repository at:" -ForegroundColor Cyan
    Write-Host "https://github.com/$username/$repoName" -ForegroundColor Yellow
} else {
    Write-Host ""
    Write-Host "[ERROR] Push failed. Make sure:" -ForegroundColor Red
    Write-Host "  1. Repository exists on GitHub" -ForegroundColor Yellow
    Write-Host "  2. You have push access" -ForegroundColor Yellow
    Write-Host "  3. Your GitHub credentials are configured" -ForegroundColor Yellow
}
