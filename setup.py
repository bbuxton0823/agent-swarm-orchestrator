#!/usr/bin/env python3
"""
Dynamic Agent Swarm Orchestrator
Setup script for pip installation
"""

from setuptools import setup, find_packages
import os

# Read README for long description
def read_readme():
    with open("README.md", "r", encoding="utf-8") as fh:
        return fh.read()

# Read requirements
def read_requirements():
    with open("requirements.txt", "r", encoding="utf-8") as fh:
        return [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="agent-swarm-orchestrator",
    version="1.0.0",
    author="Bycha Buxton",
    author_email="buxtonbycha@gmail.com",
    description="A hierarchical system for coordinating 20-100+ specialized AI agents based on task complexity analysis",
    long_description=read_readme(),
    long_description_content_type="text/markdown",
    url="https://github.com/bbuxton0823/agent-swarm-orchestrator",
    project_urls={
        "Bug Tracker": "https://github.com/bbuxton0823/agent-swarm-orchestrator/issues",
        "Documentation": "https://github.com/bbuxton0823/agent-swarm-orchestrator/docs",
        "Source Code": "https://github.com/bbuxton0823/agent-swarm-orchestrator",
        "Discussions": "https://github.com/bbuxton0823/agent-swarm-orchestrator/discussions",
    },
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Intended Audience :: Information Technology", 
        "Intended Audience :: Science/Research",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: System :: Distributed Computing",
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
    install_requires=[
        # Core dependencies only
        "pydantic>=1.8.0,<2.0.0",
        "numpy>=1.21.0",
        "rich>=10.0.0",
        "click>=8.0.0",
        "requests>=2.27.0",
    ],
    extras_require={
        "dev": [
            "pytest>=6.2.0",
            "pytest-cov>=2.12.0", 
            "pytest-mock>=3.6.0",
            "black>=22.0.0",
            "flake8>=4.0.0",
            "mypy>=0.950",
            "pre-commit>=2.15.0",
        ],
        "viz": [
            "matplotlib>=3.5.0",
            "seaborn>=0.11.0", 
            "plotly>=5.0.0",
        ],
        "monitoring": [
            "psutil>=5.8.0",
            "memory-profiler>=0.60.0",
            "prometheus-client>=0.12.0",
        ],
        "cloud": [
            "boto3>=1.20.0",
            "google-cloud-storage>=2.0.0", 
            "azure-storage-blob>=12.0.0",
        ],
        "ml": [
            "scikit-learn>=1.0.0",
            "optuna>=3.0.0",
        ],
        "all": [
            "pandas>=1.3.0",
            "matplotlib>=3.5.0",
            "seaborn>=0.11.0",
            "plotly>=5.0.0",
            "psutil>=5.8.0",
            "memory-profiler>=0.60.0",
            "prometheus-client>=0.12.0",
            "scikit-learn>=1.0.0",
            "optuna>=3.0.0",
        ]
    },
    entry_points={
        "console_scripts": [
            "swarm-orchestrator=src.orchestrator:main",
            "swarm-monitor=src.monitoring:main",
            "swarm-benchmark=src.benchmark:main",
        ],
    },
    include_package_data=True,
    package_data={
        "": ["*.md", "*.txt", "*.yaml", "*.json"],
        "examples": ["*.py"],
        "docs": ["*.md", "*.rst"],
    },
    keywords=[
        "ai", "agents", "orchestration", "swarm", "coordination", 
        "automation", "multi-agent", "distributed", "claude", "openclaw",
        "machine-learning", "artificial-intelligence", "task-automation"
    ],
    zip_safe=False,
)