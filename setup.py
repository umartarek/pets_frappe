from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as f:
    install_requires = f.read().strip().split("\n")

# Get version from __init__.py
version = "1.0.0"

setup(
    name="pets_store",
    version=version,
    description="Comprehensive Pets Store Management System with profit tracking, inventory management, and professional reports",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="Pets Store",
    author_email="info@petsstore.com",
    url="https://github.com/yourusername/pets_store",
    packages=find_packages(),
    zip_safe=False,
    include_package_data=True,
    install_requires=install_requires,
    python_requires=">=3.10",
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Framework :: Frappe",
        "Topic :: Office/Business",
        "Topic :: Software Development :: Libraries :: Application Frameworks",
    ],
    keywords="frappe erpnext pets store inventory management pos retail",
    project_urls={
        "Documentation": "https://github.com/yourusername/pets_store/blob/main/README.md",
        "Source": "https://github.com/yourusername/pets_store",
        "Tracker": "https://github.com/yourusername/pets_store/issues",
    },
)
