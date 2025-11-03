#!/usr/bin/env python3
import os

import aws_cdk as cdk

from py_webdepl.py_webdepl_stack import GrtWebdeplStack


app = cdk.App()
GrtWebdeplStack(app, "GrtWebdeplStack")

app.synth()
