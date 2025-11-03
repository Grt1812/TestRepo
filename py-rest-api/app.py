#!/usr/bin/env python3
import os

import aws_cdk as cdk

from py_rest_api.py_rest_api_stack import PyRestApiStackGrt


app = cdk.App()
PyRestApiStackGrt(app, "PyRestApiStackGrt",
    )

app.synth()
