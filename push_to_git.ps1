param(
    [string]$Message = "update"
)

$ErrorActionPreference = "Stop"

function Fail($Text) {
    Write-Error $Text
    exit 1
}

try {
    git rev-parse --is-inside-work-tree *> $null
} catch {
    Fail "Current directory is not a git repository. Run 'git init' first."
}

$remote = git remote
if (-not $remote) {
    Fail "No git remote is configured. Add one with 'git remote add origin <repo-url>'."
}

git add .

$status = git status --short
if (-not $status) {
    Write-Host "Nothing to commit."
    exit 0
}

git commit -m $Message

$branch = git branch --show-current
if (-not $branch) {
    Fail "Could not determine the current branch."
}

git push origin $branch

Write-Host "Push completed on branch '$branch'."
