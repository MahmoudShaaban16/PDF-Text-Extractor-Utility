from setuptools import setup, find_packages

setup(
    name='pdf-text-extractor',
    version='1.0.0',
    description='A command-line utility to extract text from PDF files',
    author='Mahmoud Shaaban',
    py_modules=['extract_text'],
    install_requires=[
        'pypdf>=3.0.0',
    ],
    entry_points={
        'console_scripts': [
            'pdf-extract=extract_text:main',
        ],
    },
    python_requires='>=3.7',
    classifiers=[
        'Programming Language :: Python :: 3',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
    ],
)
