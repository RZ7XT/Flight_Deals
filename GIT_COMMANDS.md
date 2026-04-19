# Git Quick Reference Commands

## Initial Setup (One Time)

```powershell
# Configure git user
git config --global user.email "your.email@gmail.com"
git config --global user.name "Your Name"

# Navigate to project
cd "c:\Users\Qusai Balaawi\PycharmProjects\Flight_Deals(Day_40)"

# Initialize repository
git init

# Add all files
git add .

# Create first commit
git commit -m "Initial commit: Flight Deals Bot"

# Add GitHub remote (replace YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/Flight_Deals.git

# Set main branch and push
git branch -M main
git push -u origin main
```

---

## Daily Development Workflow

### After Making Changes

```powershell
# Check what changed
git status

# Add changes to staging
git add .

# Or add specific file
git add filename.py

# Commit with message
git commit -m "Brief description of changes"

# Push to GitHub
git push
```

### Example Workflow

```powershell
# 1. Made changes to main.py
# 2. Check status
git status

# Output shows main.py as modified
# 3. Add all changes
git add .

# 4. Commit
git commit -m "Fix bug in flight data parsing"

# 5. Push to GitHub
git push
```

---

## Useful Commands

### View Recent Commits
```powershell
git log --oneline -5
```

### See Differences Since Last Commit
```powershell
git diff
```

### Undo Last Commit (Before Push)
```powershell
git reset --soft HEAD~1
```

### Pull Latest from GitHub (If Working with Others)
```powershell
git pull origin main
```

### Check Remote URL
```powershell
git remote -v
```

### Create New Branch
```powershell
git checkout -b feature/new-feature
```

### Switch Branches
```powershell
git checkout main
```

---

## GitHub Actions Troubleshooting Commands

### View Git Configuration
```powershell
git config --global --list
```

### Test Connection to GitHub
```powershell
ssh -T git@github.com
```

### Reset Remote (If Misconfigured)
```powershell
git remote remove origin
git remote add origin https://github.com/YOUR_USERNAME/Flight_Deals.git
```

---

## Emergency: Fresh Start

If you messed up git configuration:

```powershell
# Remove git folder (careful!)
Remove-Item -Recurse -Force .git

# Start fresh
git init
git add .
git commit -m "Fresh start"
git remote add origin https://github.com/YOUR_USERNAME/Flight_Deals.git
git branch -M main
git push -u origin main
```

---

## 📝 Commit Message Guidelines

Good commit messages:
- ✅ `Fix bug in flight data parsing`
- ✅ `Add input validation for IATA codes`
- ✅ `Improve error handling in API calls`
- ✅ `Update dependencies in requirements.txt`

Bad commit messages:
- ❌ `Fixed stuff`
- ❌ `Updates`
- ❌ `Blah`
- ❌ `test`

---

## 🚀 Quick Reference

| Task | Command |
|------|---------|
| Check status | `git status` |
| Add changes | `git add .` |
| Commit | `git commit -m "message"` |
| Push | `git push` |
| Pull | `git pull` |
| View logs | `git log --oneline` |
| Create branch | `git checkout -b name` |
| Switch branch | `git checkout main` |
| Merge branch | `git merge branch-name` |

---

## 💡 Pro Tips

1. **Commit Often**: Small, meaningful commits are better than one giant commit
2. **Descriptive Messages**: Use clear, present-tense messages
3. **Pull Before Push**: Always `git pull` before `git push` to avoid conflicts
4. **Branch for Features**: Create branches for new features, merge when done
5. **Review Before Committing**: Use `git status` and `git diff` to review changes

---

**Happy coding! 🎉**
