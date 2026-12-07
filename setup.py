from setuptools import setup, find_packages

setup(
    name="chemeng-toolkit",
    version="0.1.0",
    packages=find_packages(),
    install_requires=["requests>=2.31.0", "numpy>=1.26.0"],
    python_requires=">=3.9",
    entry_points={
        "console_scripts": [
            "chemeng-toolkit=chemeng_toolkit.cli:main",
        ],
    },
)
