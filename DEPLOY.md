# Deploying to GitHub Pages (one-time setup)

## 1. Create the repository

On GitHub: **New repository** → name it `mlops-guide` → **Public** → don't check any initialization options (no README, no .gitignore, no license — this project already has them).

## 2. Push this project

```bash
cd mlops-guide
git init
git add .
git commit -m "Initial commit: The Practical MLOps Guide"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/mlops-guide.git
git push -u origin main
```

## 3. Enable GitHub Pages

The GitHub Actions workflow (`.github/workflows/deploy.yml`) runs automatically on your first push and creates a `gh-pages` branch.

Once it finishes (check the **Actions** tab):

1. Go to **Settings → Pages**
2. Under **Build and deployment → Source**, select **Deploy from a branch**
3. Choose branch **gh-pages**, folder **/ (root)**
4. Save

## 4. Your live link

```
https://YOUR_USERNAME.github.io/mlops-guide/
```

Replace `YOUR_USERNAME` with your GitHub username here, in `README.md`, `mkdocs.yml` (`repo_url`), and in the doc pages that link to `examples/churn-pipeline`.

## 5. Every future update

```bash
git add .
git commit -m "Update guide"
git push
```
