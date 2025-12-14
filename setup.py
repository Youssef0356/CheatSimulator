from setuptools import setup, find_packages

setup(
    name="ai356",
    version="0.1.0",
    description="An AI bot that answers C programming questions in French.",
    long_description=open("README.md", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    author="Your Name",
    packages=find_packages(),
    python_requires=">=3.9",
    install_requires=[
        "openai",
        "pyperclip"
    ],
    entry_points={
        "console_scripts": [
            "ai356=ai356.main:main",
        ],
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
)
