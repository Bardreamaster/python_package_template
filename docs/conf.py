# Configuration file for the Sphinx documentation builder.
#
# The English and the Chinese documentation are two independent source trees:
# docs/en and docs/zh. Both trees use this file. Select the Chinese settings
# with the Sphinx tag "zh":
#
#   sphinx-build -c docs docs/en docs/build/html/en
#   sphinx-build -c docs -t zh docs/zh docs/build/html/zh
#
# docs/build_docs.py runs both builds and writes the files of the site root.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

import os
import sys
from importlib.metadata import version as package_version
from pathlib import Path
from urllib.parse import urlsplit

from matplotlib import font_manager
from sphinx.util import logging

# Make docstring_parser.py importable.
sys.path.insert(0, str(Path(__file__).parent))

# Sphinx puts the "tags" object into the namespace of this file.
docs_language = "zh" if tags.has("zh") else "en"  # noqa: F821

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = "python_package_template"
copyright = "2025, Wei Jinqi"
author = "Wei Jinqi"
# The version has one source: pyproject.toml. Install the package to read it.
release = package_version("python-package-template")
version = release
language = "zh_CN" if docs_language == "zh" else "en"

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = [
    "autodoc2",
    "myst_parser",
    "sphinx_copybutton",
    "sphinx.ext.napoleon",
    "sphinxext.opengraph",
    "notfound.extension",
]

templates_path = ["_templates"]
exclude_patterns = []

# Options for autodoc2 extension. The path is relative to the source tree.
autodoc2_packages = [
    "../../src/python_package_template",
]
autodoc2_module_all_regexes = []
# Do not show names that start with an underscore.
autodoc2_hidden_objects = ["inherited", "private"]

# autodoc2_render_plugin = "myst"
autodoc2_docstring_parser_regexes = [
    # this will render all docstrings as Markdown
    (r".*", "docstring_parser"),
]
## ignore all warnings from this package
# nitpick_ignore_regex = [
#     ("py:.*", r"python_package_template\..*"),
# ]

# myst config
## enable md docstring
myst_enable_extensions = [
    "colon_fence",
    "fieldlist",
]


# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = "furo"

# build_docs.py sets DOCS_BASE_URL to the public address of the site.
site_base_url = os.environ.get("DOCS_BASE_URL", "").rstrip("/")
if site_base_url:
    html_baseurl = f"{site_base_url}/{docs_language}/"
# The path of the site on its host, for example "/" or "/repository/".
site_path = urlsplit(site_base_url).path + "/"

# The language link in the sidebar. See _templates/sidebar/language.html.
html_context = {
    "other_language": "en" if docs_language == "zh" else "zh",
    "other_language_name": "English" if docs_language == "zh" else "中文",
    "site_path": site_path,
}
html_sidebars = {
    "**": [
        "sidebar/brand.html",
        "sidebar/language.html",
        "sidebar/search.html",
        "sidebar/scroll-start.html",
        "sidebar/navigation.html",
        "sidebar/ethical-ads.html",
        "sidebar/scroll-end.html",
        "sidebar/variant-selector.html",
    ]
}

# Options for Furo theme
source_repository = "https://github.com/Bardreamaster/python_package_template"
source_branch = "main"
source_directory = f"docs/{docs_language}/"
html_theme_options = {
    "source_repository": source_repository,
    "source_branch": source_branch,
    "source_directory": source_directory,
    "top_of_page_buttons": ["view", "edit"],
}

# -- Options for share cards -------------------------------------------------
# https://sphinxext-opengraph.readthedocs.io/
# The build makes one card image for each page from its title and description.

ogp_site_url = f"{site_base_url}/{docs_language}/" if site_base_url else ""
ogp_locale = "zh_CN" if docs_language == "zh" else "en_US"
ogp_custom_meta_tags = [f'<meta property="og:locale" content="{ogp_locale}" />']
ogp_social_cards = {}
if docs_language == "zh":
    # The default font has no Chinese characters. Use the first installed font.
    chinese_fonts = [
        "Noto Sans CJK SC",
        "Noto Sans SC",
        "PingFang SC",
        "Hiragino Sans GB",
        "Microsoft YaHei",
    ]
    installed_fonts = set(font_manager.get_font_names())
    card_font = next((name for name in chinese_fonts if name in installed_fonts), None)
    if card_font:
        # Cards break lines only at spaces. Keep the Chinese description on one line.
        ogp_social_cards = {"font": card_font, "description_max_length": 40}
    else:
        ogp_social_cards = {"enable": False}
        logging.getLogger(__name__).warning(
            "No Chinese font found. The Chinese pages have no share cards. "
            "Install one of these fonts: %s",
            ", ".join(chinese_fonts),
        )

# -- Options for the 404 page ------------------------------------------------
# https://sphinx-notfound-page.readthedocs.io/
# This is the page of one language. build_docs.py writes the page of the site root.

notfound_urls_prefix = f"{site_path}{docs_language}/"
home_url = f"{notfound_urls_prefix}index.html"
search_url = f"{notfound_urls_prefix}search.html"
if docs_language == "zh":
    notfound_context = {
        "title": "找不到页面",
        "body": (
            "<h1>找不到页面</h1>"
            "<p>这个地址没有对应的页面，它可能已经移动或删除。</p>"
            f'<p><a href="{home_url}">回到首页</a>，'
            f'或者<a href="{search_url}">搜索文档</a>。</p>'
        ),
    }
else:
    notfound_context = {
        "title": "Page not found",
        "body": (
            "<h1>Page not found</h1>"
            "<p>There is no page at this address. "
            "The page can have a new address, or it was removed.</p>"
            f'<p><a href="{home_url}">Go to the home page</a> '
            f'or <a href="{search_url}">search the documentation</a>.</p>'
        ),
    }
