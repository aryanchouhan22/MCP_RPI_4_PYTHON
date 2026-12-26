
"""
Installation configuration for the MCP4922 DAC package.
"""

import os
from setuptools import setup, find_packages


def fetch_readme():
    """Load project documentation from README.md."""
    project_dir = os.path.dirname(os.path.abspath(__file__))
    readme_path = os.path.join(project_dir, "README.md")

    if os.path.isfile(readme_path):
        with open(readme_path, encoding="utf-8") as readme:
            return readme.read()

    return "A Python package for controlling the MCP4922 DAC using Raspberry Pi."


setup(
    name="rpi-mcp4922",
    version="1.0.0",

    author="mrwunderbar666",
    author_email="",

    maintainer="AymericFerreira",
    maintainer_email="aymeric.ferreira@gmail.com",

    description="Python package to interface with MCP4922 DAC on Raspberry Pi",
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
