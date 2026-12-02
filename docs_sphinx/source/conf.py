project = 'Scaff Search'
copyright = '2026, Scaff Search'
author = 'Scaff Search Team'
release = '2.0.0'

extensions = [
    'sphinx.ext.autodoc',
    'sphinx.ext.viewcode',
    'myst_parser',
    'sphinx_copybutton',
]

html_theme = 'sphinx_rtd_theme'
html_theme_options = {
    'display_version': True,
    'prev_next_buttons_location': 'bottom',
    'style_external_links': True,
}

html_context = {
    'display_github': True,
    'github_user': 'scaff-search',
    'github_repo': 'scaff-search',
    'github_version': 'main',
    'conf_py_path': '/docs_sphinx/source/',
}
