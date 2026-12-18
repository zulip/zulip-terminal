import codecs
import os

from setuptools import find_packages, setup

from zulipterminal.version import ZT_VERSION


def long_description():
    if not (os.path.isfile("README.md") and os.access("README.md", os.R_OK)):
        return ""

    with codecs.open("README.md", encoding="utf8") as f:
        source = f.read()

        # Skip first line (assumed to have title) to reduce duplication
        return "\n".join(source.splitlines()[1:])


testing_minimal_deps = [
    "pytest>=7.4.0,<8.0.0",  # 8.0.0 drops support for Python 3.7
    "pytest-mock>=3.10.0,<3.12.0",  # 3.12.0 drops support for Python 3.7
]

testing_plugin_deps = [
    "pytest-cov>=4.0.0,<5.0.0",  # 5.0.0 drops support for Python 3.7 (6.0.0 drops 3.8)
]

testing_deps = testing_minimal_deps + testing_plugin_deps

linting_deps = [
    "isort~=5.11.0,<5.12.0",  # 5.12.0 drops support for Python 3.7, 6.0.0 drops 3.8
    "black==23.3.0",  # Later versions drop support for Python 3.7
    "ruff==0.0.267",
    "codespell[toml]==2.2.5,<2.2.6",  # 2.2.6 drops support for Python 3.7
    "typos>=1.32.0",
]

gitlint_deps = [
    "gitlint~=0.18.0",
]

typing_deps = [
    "lxml-stubs",
    "mypy~=1.8.0",  # >=1.9.0 requires Python 3.8+, >=1.15.0 requires 3.9+
    "types-beautifulsoup4",
    "types-pygments",
    "types-python-dateutil",
    "types-tzlocal",
    "types-pytz",
    "types-requests",
]

helper_deps = [
    "pudb==2022.1.1",
    "snakeviz>=2.1.1",
    "requests>=2.25.0",  # Added for debug_helper.py
]

setup(
    name="zulip-term",
    version=ZT_VERSION,
    description="Zulip's official terminal client",
    long_description=long_description(),
    long_description_content_type="text/markdown",
    url="https://github.com/zulip/zulip-terminal",
    author="Zulip Open Source Project",
    author_email="zulip-devel@googlegroups.com",
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: End Users/Desktop",
        "Topic :: Communications :: Chat",
        "License :: OSI Approved :: Apache Software License",
        "Programming Language :: Python :: 3 :: Only",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
        "Programming Language :: Python :: Implementation :: CPython",
        "Programming Language :: Python :: Implementation :: PyPy",
    ],
    project_urls={
        "Changelog": "https://github.com/zulip/zulip-terminal/blob/main/CHANGELOG.md",
        "FAQs": "https://github.com/zulip/zulip-terminal/blob/main/docs/FAQ.md",
        "Issues": "https://github.com/zulip/zulip-terminal/issues",
        "Hot Keys": "https://github.com/zulip/zulip-terminal/blob/main/docs/hotkeys.md",
    },
    python_requires=">=3.7",
    keywords="",
    packages=find_packages(exclude=["tests", "tests.*"]),
    zip_safe=True,
    entry_points={
        "console_scripts": [
            "zulip-term = zulipterminal.cli.run:main",
            "zulip-term-check-symbols = zulipterminal.scripts.render_symbols:main",
            # Added debug helper with proper path
            "zulip-term-debug = zulipterminal.scripts.debug_helper:main",
        ],
    },
    extras_require={
        "dev": testing_deps + linting_deps + typing_deps + helper_deps + gitlint_deps,
        "testing": testing_deps,
        "testing-minimal": testing_minimal_deps,  # extra must be hyphenated
        "linting": linting_deps,
        "gitlint": gitlint_deps,
        "typing": typing_deps,
    },
    tests_require=testing_deps,
    install_requires=[
        "urwid~=2.1.2",
        "zulip>=0.8.2,<0.9.0",  # Next release, 0.9.0, requires Python 3.9
        "urwid_readline>=0.15.1",
        "beautifulsoup4>=4.13.4",
        "lxml>=5.3.0; implementation_name != 'pypy' or python_version >= '3.9'",
        # lxml 6 has no PyPy 3.8 wheels, and 6.2.0 cannot be built on Python 3.8
        "lxml>=5.3.0,<6; implementation_name == 'pypy' and python_version == '3.8'",
        # lxml 5 cannot be imported on PyPy 3.7
        "lxml==4.9.4; implementation_name == 'pypy' and python_version < '3.8'",
        "pygments>=2.17.2,<2.18.0",  # 2.18.0 will drop support for Python 3.7
        "typing_extensions>=4.6.0",
        "python-dateutil>=2.8.2",
        "pytz>=2025",  # Can use native support from Python 3.9 onwards
        "tzlocal>=5.0,<5.1",  # 5.1 will drop support for Python 3.7
        "pyperclip>=1.9.0",
    ],
)
