#!/usr/bin/env python3
"""
YouTube CLI - A terminal-based YouTube client
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read the long description from README
this_directory = Path(__file__).parent
long_description = (this_directory / "README.md").read_text()

setup(
    name="youtube-cli",
    version="1.0.0",
    author="YouTube CLI Contributors",
    author_email="",
    description="A powerful command-line interface for YouTube with search, playback, comments, and more",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/youtube-cli",
    packages=find_packages(),
    py_modules=[
        'yt_cli',
        'auth',
        'config',
        'search',
        'history',
        'player',
        'interactions',
        'video_details',
        'comments',
        'share',
        'setup_wizard'
    ],
    install_requires=[
        'google-api-python-client>=2.108.0',
        'google-auth-oauthlib>=1.2.0',
        'google-auth-httplib2>=0.2.0',
        'inquirer>=3.1.3',
        'rich>=13.7.0',
        'yt-dlp>=2023.12.30',
        'isodate>=0.6.1',
    ],
    extras_require={
        'dev': [
            'pytest>=7.0.0',
            'black>=22.0.0',
            'flake8>=4.0.0',
        ]
    },
    entry_points={
        'console_scripts': [
            'youtube=yt_cli:main',
        ],
    },
    classifiers=[
        'Development Status :: 4 - Beta',
        'Intended Audience :: End Users/Desktop',
        'Topic :: Multimedia :: Video',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.7',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Operating System :: OS Independent',
    ],
    python_requires='>=3.7',
    include_package_data=True,
    package_data={
        '': ['save_geometry.lua'],
    },
    keywords='youtube cli terminal video player mpv search comments',
)
