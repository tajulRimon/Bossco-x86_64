#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build Configuration - Cython diye _nativeinfo.pyx -> .so banay."""
from setuptools import setup
from Cython.Build import cythonize

setup(
    name="Bossco",
    version="2.0",
    description="Device Information & Architecture Checker - Termux x86_64",
    ext_modules=cythonize(
        "_nativeinfo.pyx",
        compiler_directives={"language_level": "3"},
    ),
)
