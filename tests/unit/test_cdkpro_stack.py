import aws_cdk as core
import aws_cdk.assertions as assertions

from cdkpro.cdkpro_stack import CdkproStack

# example tests. To run these tests, uncomment this file along with the example
# resource in cdkpro/cdkpro_stack.py
def test_sqs_queue_created():
    app = core.App()
    stack = CdkproStack(app, "cdkpro")
    template = assertions.Template.from_stack(stack)

#     template.has_resource_properties("AWS::SQS::Queue", {
#         "VisibilityTimeout": 300
#     })
