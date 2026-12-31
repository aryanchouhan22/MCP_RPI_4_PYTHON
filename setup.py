"""
Setup script for installing and configuring the MCP4922 DAC Python package.
"""

import os
from setuptools import setup, find_packages


def fetch_readme():
    """Retrieve the project description from the README.md file."""
    base_dir = os.path.dirname(os.path.abspath(__file__))
    readme_file = os.path.join(base_dir, "README.md")

    if os.path.isfile(readme_file):
        with open(readme_file, encoding="utf-8") as file:
            return file.read()

    return "A Python library for interfacing with the MCP4922 DAC on Raspberry Pi."


setup(
    name="rpi-mcp4922",
    version="1.0.0",

    author="mrwunderbar666",
    author_email="",

    maintainer="AymericFerreira",
    maintainer_email="aymeric.ferreira@gmail.com",

    description="A Python interface for operating the MCP4922 DAC with Raspberry Pi",
    long_description=fetch_readme(),
    long_description_content_type="text/markdown",

    url="https://github.com/mrwunderbar666/Python-RPi-MCP4922",

    packages=find_packages(),

    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: POSIX :: Linux",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
        "Topic :: System :: Hardware",
        "Topic :: System :: Hardware :: Hardware Drivers",
    ],

    python_requires=">=3.7",

    install_requires=[
        "RPi.GPIO>=0.7.0",
        "spidev>=3.4",
    ],

    extras_require={
        "dev": [
            "pytest",
            "ruff",
        ],
    },

    keywords=[
        "raspberry pi",
        "mcp4922",
        "dac",
        "spi",
        "gpio",
        "digital to analog",
    ],

    project_urls={
        "Bug Reports": "https://github.com/mrwunderbar666/Python-RPi-MCP4922/issues",
        "Source": "https://github.com/mrwunderbar666/Python-RPi-MCP4922",
    },
)
