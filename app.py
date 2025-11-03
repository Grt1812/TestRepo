#!/usr/bin/env python3
import os

import aws_cdk as cdk

from cdkpro.cdkpro_stack import CdkproStack
from cdkpro.py_handler_stack import PyHandlerStackGrt


app = cdk.App()
starter_stack = CdkproStack(app, "CdkproStack")
PyHandlerStackGrt(app, "PyHandlerStackGrt", bucket=starter_stack.cool_bucket)


app.synth()
   