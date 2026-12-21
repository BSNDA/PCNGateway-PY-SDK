#############################################
# File Name: setup.py
# Author: helailiang
# Mail: helailiang@reddatetech.com
# Created Time:  2020-04-26 01:25:34 AM
#############################################


from setuptools import setup, find_packages

with open("README.md", "r", encoding='utf-8') as fh:
    long_description = fh.read()

setup(
    name = "bsn_sdk_py",
    version = "1.0.7",
    keywords = ("bsn","fabric", "bsnbase", "bsn_sdk_py", "bsn_sdk_python"),
    description = "this is the bsn Call the gateway sdk",
    long_description = long_description,
    long_description_content_type="text/markdown",
    license = "MIT Licence",
    url = "https://github.com/BSNDA/PCNGateway-PY-SDK",
    author = "helailiang",
    author_email = "helailiang@reddatetech.com",

    packages = find_packages(),
    include_package_data = True,
    platforms = "any",
    classifiers=[
            "Programming Language :: Python :: 3",
            "License :: OSI Approved :: MIT License",
            "Operating System :: OS Independent",
        ],
    python_requires='>=3.10',
    install_requires=['hkdf==0.0.3',
                      'cryptography==51.0.1',
                      'protobuf==7.37.1',
                      'pycryptodomex==3.24.2',
                      'pyOpenSSL==26.5.1',
                      'requests==2.34.2',
                      'six==1.17.0',
                      'urllib3==2.8.0',
                      ]
)