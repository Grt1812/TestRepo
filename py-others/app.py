#!/usr/bin/env python3
import os

import aws_cdk as cdk

from py_others.py_others_stack import GrtOthersStack
from py_others.policy_checker import PolicyChecker
from py_others.py_constructs import GrtConstructsStack


app = cdk.App()
others_stack = GrtOthersStack(app, "GrtOthersStack")
GrtConstructsStack(app, 'GrtConstructsStack')
cdk.Tags.of(others_stack).add('stage', 'test')
cdk.Tags.of(others_stack).add('storage', 'main',
                              include_resource_types=['AWS::S3::Bucket'],
                              priority=150)
cdk.Tags.of(others_stack).add('storage', 'aux',
                              include_resource_types=['AWS::S3::Bucket'])

cdk.Aspects.of(app).add(PolicyChecker())
app.synth()
