# 文档

## 结构

英文文档在 `docs/en/`，中文文档在 `docs/zh/`。
两个目录是各自独立的源文件树，文件和章节一一对应。
每棵树分三部分：`user/`、`developer/`、`agents/`。

API 参考从 docstring 生成。
构建时 Sphinx 把它写进 `docs/<语言>/apidocs/`，Git 会忽略这些目录。

## 写作

- 每次改动两种语言都要改，两边的信息保持一致。
- 英文按 Simplified Technical English 来写：句子短，用主动语态，一个词只表示一个意思。
- 中文直接用中文写，不要对着英文逐句翻译。
- 新术语加进术语表，两种语言都加。

## 构建

```bash
uv run python docs/build_docs.py
```

脚本会构建两种语言，站点输出到 `docs/build/html/`：

| 路径 | 内容 |
| --- | --- |
| `index.html` | 跳转到 `en/`。 |
| `404.html` | 中英文都有的 404 页。`en/` 和 `zh/` 下另有各自语言的 404 页。 |
| `en/`、`zh/` | 两种语言的文档。 |
| `llms.txt`、`llms-full.txt` | 给 agent 用的页面索引和全文。`zh/` 下另有一份中文的。 |

加上 `--strict`，Sphinx 一有警告构建就失败。CI 用的就是这个选项。

本地预览：

```bash
uv run python -m http.server 8000 -d docs/build/html
```

然后打开 <http://localhost:8000>。

想在改动后自动重建某一种语言，运行：

```bash
uv run sphinx-autobuild -c docs docs/en docs/build/html/en
uv run sphinx-autobuild -c docs -t zh docs/zh docs/build/html/zh
```

## 分享卡片

把链接发到聊天软件或社交平台时，对方看到的预览就是分享卡片（share card）。
构建时会给每一页生成一张卡片图，并在页面里写好 Open Graph 标签。
卡片上的文字取自页面标题和正文开头；正文开头没有可用的文字时，描述改用首页的。

中文卡片需要中文字体，可用的字体列在 `docs/conf.py` 里。
macOS 和 Windows 自带其中一种；Debian 和 Ubuntu 要安装 `fonts-noto-cjk`。
找不到字体时，构建会给出警告，中文页面就没有卡片。

中文页面的标题不要超过 16 个字：卡片只在空格处换行，再长就会超出画面。

想换颜色或 logo，在 `docs/conf.py` 里设置 [`ogp_social_cards`](https://sphinxext-opengraph.readthedocs.io/en/latest/socialcards.html)。

## 404 页

| 页面 | 来源 | 用在哪里 |
| --- | --- | --- |
| `404.html` | `docs/_templates/root_404.html` | GitHub Pages 的所有地址；Cloudflare 上 `en/`、`zh/` 以外的地址。 |
| `en/404.html`、`zh/404.html` | `docs/conf.py` 里的 `notfound_context` | Cloudflare 上 `en/`、`zh/` 里的地址。 |

用 `python -m http.server` 预览时，访问不存在的地址不会显示这些页面。

## 部署

仓库里有两个部署 workflow，一个发布到 GitHub Pages，一个发布到 Cloudflare。
用哪一个由仓库变量 `DOCS_DEPLOY_TARGET` 决定；没有设这个变量时，两个都不部署。

| `DOCS_DEPLOY_TARGET` | Workflow | 需要的设置 |
| --- | --- | --- |
| `github-pages` | `gh-pages.yml` | 在 **Settings > Pages** 里把 **Source** 设为 **GitHub Actions**。 |
| `cloudflare` | `cloudflare.yml` | 添加 secret `CLOUDFLARE_API_TOKEN` 和 `CLOUDFLARE_ACCOUNT_ID`，并在 `docs/wrangler.jsonc` 里填好 Worker 的名字。 |

部署到 Cloudflare 时，还要把仓库变量 `DOCS_BASE_URL` 设为站点地址，`llms.txt` 里的链接、分享卡片和 404 页用的都是它。
没有设这个变量时，分享卡片和 404 页改用 `pyproject.toml` 里的 `Documentation` 地址。
