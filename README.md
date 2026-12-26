# Modern Power Systems Engineering

From classical power networks to cyber-physical smart grids: 40 one-hour sessions in seven modules, published as a Jupyter Book.

## Build it on your computer

You need Python 3.10 to 3.13.

```
pip install -r requirements.txt
jupyter-book build .
```

Then open `_build/html/index.html` in a browser.

## Publish it on GitHub

1. Create an empty repository on GitHub, for example `power-systems-course`.
2. In that repository, open **Settings → Pages** and set **Source** to **GitHub Actions**.
3. From this folder, run the commands below with your own username and repository name:

```
git init -b main
git add .
git commit -m "Start course book"
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```

Pushing does not publish the site. To publish or update it, open **Actions → Build and publish the course** in the repository and click **Run workflow**, or run `gh workflow run deploy.yml`. The site is then built and published at `https://YOUR-USERNAME.github.io/YOUR-REPOSITORY/`. The build fills in the GitHub button's link by itself.

On a free GitHub plan, the repository must be public to use GitHub Pages.
