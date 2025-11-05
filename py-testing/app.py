#!/usr/bin/env python3
import os

import aws_cdk as cdk

from py_testing.py_testing_stack import GrtSimpleStack


app = cdk.App()
GrtSimpleStack(app, "GrtSimpleStack")

app.synth()
