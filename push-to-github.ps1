# PowerShell script to push Miami Housing ML Analysis to GitHub

Write-Host "==========================================" -ForegroundColor Cyan
Write-Host "Push to GitHub" -ForegroundColor Cyan
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host ""

# Check if remote already exists
$remoteExists = git remote get-url origin 2>$null
if ($remoteExists) {
    Write-Host "Current remote origin: $remoteExists" -ForegroundColor Yellow
    $change = Read-Host "Do you want to change it? (y/n)"
    if ($change -eq 'y') {
        git remote remove origin
    } else {
        Write-Host "Using existing remote..." -ForegroundColor Green
        git push -u origin main
        exit
    }
}

Write-Host ""
Write-Host "Enter your GitHub repository URL:" -ForegroundColor Yellow
Write-Host "  Example: https://github.com/username/miami-housing-ml-analysis.git" -ForegroundColor Gray
Write-Host "  Or: git@github.com:username/miami-housing-ml-analysis.git" -ForegroundColor Gray
Write-Host ""

$repoUrl = Read-Host "Repository URL"

if ([string]::IsNullOrWhiteSpace($repoUrl)) {
    Write-Host "[ERROR] Repository URL cannot be empty!" -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "Adding remote origin..." -ForegroundColor Yellow
git remote add origin $repoUrl

if ($LASTEXITCODE -ne 0) {
    Write-Host "[ERROR] Failed to add remote. Check your URL." -ForegroundColor Red
    exit 1
}

Write-Host "[SUCCESS] Remote added" -ForegroundColor Green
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
    $repoUrl -replace '\.git$', '' | Write-Host -ForegroundColor Yellow
} else {
    Write-Host ""
    Write-Host "[ERROR] Push failed. Common issues:" -ForegroundColor Red
    Write-Host "  1. Repository doesn't exist - create it on GitHub first" -ForegroundColor Yellow
    Write-Host "  2. Authentication failed - check your GitHub credentials" -ForegroundColor Yellow
    Write-Host "  3. Wrong URL - verify the repository URL" -ForegroundColor Yellow
}
