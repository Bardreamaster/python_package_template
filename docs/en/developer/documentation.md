# Documentation

## Structure

The English documentation is in `docs/en/`. The Chinese documentation is in `docs/zh/`.
The two directories are independent source trees with the same files and the same sections.
Each tree has three parts: `user/`, `developer/` and `agents/`.

The API reference comes from the docstrings.
Sphinx writes it to `docs/<language>/apidocs/` during the build. Git ignores these directories.

## Write

- Make each change in both languages. The two versions must give the same information.
- Write the English pages in Simplified Technical English: short sentences, active voice, one word for one meaning.
- Write the Chinese pages as original Chinese text. Do not translate sentence by sentence.
- Add new terms to the glossary in both languages.

## Build

```bash
uv run python docs/build_docs.py
```

The script builds both languages and writes the site to `docs/build/html/`:

| Path | Content |
| --- | --- |
| `index.html` | Redirect to `en/`. |
| `404.html` | The "page not found" page in both languages. `en/` and `zh/` each have their own page. |
| `en/`, `zh/` | The two languages. |
| `llms.txt`, `llms-full.txt` | The page index and the full text for agents. `zh/` has its own two files. |

Add `--strict` to stop the build when Sphinx gives a warning. The CI uses this option.

To see the result, run:

```bash
uv run python -m http.server 8000 -d docs/build/html
```

Then open <http://localhost:8000>.

To build one language again after each change, run:

```bash
uv run sphinx-autobuild -c docs docs/en docs/build/html/en
uv run sphinx-autobuild -c docs -t zh docs/zh docs/build/html/zh
```

## Share cards

A share card is the preview that a chat or social media application shows for a link.
The build makes one card image for each page and adds the Open Graph tags to the page.
The text of the card is the title and the first text of the page.
A page that has no such text uses the description of the home page.

The Chinese cards need a Chinese font. `docs/conf.py` has the list of fonts that it can use.
macOS and Windows include one of them. On Debian and Ubuntu, install `fonts-noto-cjk`.
Without a font, the build gives a warning and the Chinese pages have no cards.

Keep the Chinese page titles to 16 characters or fewer. A card breaks lines only at spaces.

To change the colors or the logo, set [`ogp_social_cards`](https://sphinxext-opengraph.readthedocs.io/en/latest/socialcards.html) in `docs/conf.py`.

## 404 pages

| Page | Source | Used by |
| --- | --- | --- |
| `404.html` | `docs/_templates/root_404.html` | GitHub Pages for all addresses. Cloudflare for addresses outside `en/` and `zh/`. |
| `en/404.html`, `zh/404.html` | `notfound_context` in `docs/conf.py` | Cloudflare for addresses in `en/` and `zh/`. |

`python -m http.server` does not use these pages for unknown addresses.

## Deploy

The repository has one deployment workflow for GitHub Pages and one for Cloudflare.
The repository variable `DOCS_DEPLOY_TARGET` selects the workflow. Without the variable, no workflow deploys.

| `DOCS_DEPLOY_TARGET` | Workflow | Setup |
| --- | --- | --- |
| `github-pages` | `gh-pages.yml` | In **Settings > Pages**, set **Source** to **GitHub Actions**. |
| `cloudflare` | `cloudflare.yml` | Add the secrets `CLOUDFLARE_API_TOKEN` and `CLOUDFLARE_ACCOUNT_ID`. Set the Worker name in `docs/wrangler.jsonc`. |

For Cloudflare, also set the repository variable `DOCS_BASE_URL` to the address of the site.
The build uses this address for the links in `llms.txt`, the share cards and the 404 pages.
Without the variable, the share cards and the 404 pages use the `Documentation` URL in `pyproject.toml`.
