# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

import sys, os

sys.path.append(os.path.abspath('exts'))

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = 'K210 CanMV'
copyright = '2025 嘉楠 | ' + '京ICP备2025124317号 | 京公网安备11010802045870号'
# author = 'Canaan'
# release = '0.1'

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = [
    'report_bug_button',
    'sphinx_copybutton',
    'myst_parser',
    'sphinx_multiversion',
    'sphinxcontrib.mermaid'
]

html_static_path = ['_static']

source_suffix = {
    '.rst': 'restructuredtext',
    '.md': 'markdown',
}
html_title = "K210 CanMV"

templates_path = ['_templates']
exclude_patterns = []

language = 'zh_CN'

# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

myst_heading_anchors = 4
suppress_warnings = ["myst.header"]

html_copy_source = False
html_show_sourcelink = False

html_favicon = 'favicon.ico'

# html_show_sphinx = False

# html_theme = 'alabaster'
html_theme = "sphinx_book_theme"
html_static_path = ['_static']
html_copy_source = True
html_show_sourcelink = False

# if want to add top nav for canann, enable this.
# html_css_files = ['topbar.css']
html_css_files = ['topbar.css', 'custom-theme.css','auto-nums.css', 'kdocs-ai-assistant.css']

html_js_files = [
    'transform.js'
]

# 固定使用亮色主题，不随浏览器/系统暗色模式自动切换。
# 配合 _static/custom-theme.css 里隐藏掉的 .theme-switch-button 按钮，
# 两者必须同时配置：只隐藏按钮而不固定 default_mode 的话，系统是暗色模式的访客
# 页面会被动显示为暗色，却没有按钮能再切回亮色。
#
# kdocs_ai_chip / kdocs_ai_sdk：AI 助手（小K）固定上下文，由
# _templates/layout.html 读取注入 window.KDOCS_AI_FIXED_CONTEXT，
# 本项目内容固定是 K210 CanMV（MicroPython），直接指定可以避免机器人
# 反问，提高回答准确性（bbs-frontend 仓库 docs/站点对接文档.md 第
# 4.3/11.1节）。
html_context = {
    "default_mode": "light",
    "kdocs_ai_chip": "k210",
    "kdocs_ai_sdk": "canmv",
}

html_theme_options = {
    "repository_url": "https://github.com/kendryte/canmv_docs",
    'collapse_navigation': True,
    'navigation_depth': 7,
    "show_navbar_depth": 2,
    "use_repository_button": True,
    "primary_sidebar_end": ["versionsFlex.html"],
    "footer_start": ["Fleft.html"],
    "footer_center": ["Footer.html"],
    "footer_end" : ["Fright.html"],
    "navbar_start" : ['logo.html'],
    "navbar_center" : ['nav.html'],
    "navbar_end" : ['login.html'],
    "article_footer_items": ["content.html"]
    # Bug 反馈按钮已改为通过 exts/report_bug_button.py 这个 Sphinx 扩展，
    # 用 header_buttons 配置机制追加到 article-header-buttons.html 生成的
    # 按钮组里（和下载/全屏/源码按钮同一套渲染逻辑），不再需要单独的模板文件，
    # 因此这里恢复为主题默认值即可。
}
if language == 'en':
    html_theme_options["footer_start"] = ["FleftEn.html"]
    html_theme_options["footer_center"] = ["FooterEn.html"]
    html_theme_options["footer_end"] = ["FrightEn.html"]