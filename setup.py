"""setup.py file."""

import uuid

from setuptools import setup, find_packages

__author__ = 'Kusen81 <kusen81@gmail.com>'

with open("requirements.txt", "r") as fs:
    reqs = [r for r in fs.read().splitlines() if (len(r) > 0 and not r.startswith("#"))]

setup(
    name="napalm-3com",
    version="0.1.0",
    packages=find_packages(),
    author="Kusen81",
    author_email="kusen81@gmail.com",
    description="3com driver for Napalm",
    classifiers=[
        'Topic :: Utilities',
         'Programming Language :: Python',
         'Programming Language :: Python :: 2',
         'Programming Language :: Python :: 2.7',
        'Operating System :: POSIX :: Linux',
        'Operating System :: MacOS',
    ],
    url="https://github.com/napalm-automation/napalm-3com",
    include_package_data=True,
    install_requires=reqs,
)
