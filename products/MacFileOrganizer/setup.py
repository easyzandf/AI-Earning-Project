from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="mac-file-organizer",
    version="1.0.0",
    author="AI-Earning-Project Team",
    author_email="contact@ai-earning-project.com",
    description="macOS智能文件自动整理工具",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/ai-earning-project/MacFileOrganizer",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: End Users/Desktop",
        "Topic :: Desktop Environment :: File Managers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Operating System :: MacOS :: MacOS X",
        "Operating System :: POSIX",
    ],
    python_requires=">=3.9",
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "macfileorganizer=mac_file_organizer.cli:main",
            "mfo=mac_file_organizer.cli:main",
        ],
    },
    include_package_data=True,
    package_data={
        "mac_file_organizer": ["config.yaml", "templates/*", "data/*"],
    },
    project_urls={
        "Bug Reports": "https://github.com/ai-earning-project/MacFileOrganizer/issues",
        "Source": "https://github.com/ai-earning-project/MacFileOrganizer",
        "Documentation": "https://macfileorganizer.readthedocs.io/",
    },
    keywords=[
        "file organizer",
        "macos",
        "automation",
        "ai",
        "file management",
        "productivity",
    ],
)