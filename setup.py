#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Setup script for LogSmith-CLI."""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="logsmith-cli",
    version="1.0.0",
    author="LogSmith Team",
    author_email="logsmith@example.com",
    description="🔥 Intelligent Log Analysis & Anomaly Detection Engine",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/gitstq/LogSmith-CLI",
    py_modules=["logsmith"],
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Intended Audience :: System Administrators",
        "Topic :: Software Development :: Debuggers",
        "Topic :: System :: Logging",
        "Topic :: Utilities",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
    entry_points={
        "console_scripts": [
            "logsmith=logsmith:main",
        ],
    },
    keywords="log analysis cli terminal debugging monitoring anomaly detection",
    project_urls={
        "Bug Reports": "https://github.com/gitstq/LogSmith-CLI/issues",
        "Source": "https://github.com/gitstq/LogSmith-CLI",
    },
)
