# -*- coding: utf-8 -*-
"""
Setup script for flow-captcha-solver
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="flow-captcha-solver",
    version="1.0.1",
    author="Nguyen Van Son",
    author_email="sondev2k@gmail.com",
    description="A Python library to solve reCAPTCHA v3 for Google Labs Flow projects",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/sonrasa2k/flow-captcha-solver",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
    ],
    python_requires=">=3.8",
    install_requires=[
        "playwright>=1.40.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "pytest-asyncio>=0.21.0",
        ],
    },
)
