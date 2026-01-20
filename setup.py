# setup.py
from setuptools import setup, find_packages





with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name = "cencalang_core",
    version = "1.0.0",
    author = "Rodolfo Casan",
    author_email = "contact.christcastr@gmail.com",
    description = "Librería de traducción con soporte optimizado para múltiples idiomas (incluyendo chino)",
    long_description = long_description,
    long_description_content_type = "text/markdown",
    url = "https://github.com/rodolfocasan/cencalang_core",
    packages = find_packages(),
    classifiers = [
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires = ">=3.7",
    install_requires = [
        "deep-translator>=1.11.4",
    ],
)