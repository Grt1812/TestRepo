import aws_cdk as core
import aws_cdk.assertions as assertions
import pytest
from aws_cdk.assertions import Match, Capture
import json

from py_testing.py_testing_stack import GrtSimpleStack


@pytest.fixture(scope="session")
def simple_template():
    app = core.App()
    stack = GrtSimpleStack(app, "py-testing")
    template = assertions.Template.from_stack(stack)
    return template


def test_lambda_props(simple_template):
    simple_template.has_resource_properties(
        "AWS::Lambda::Function", {
            "Runtime": "python3.10"
            }
    )
    simple_template.resource_count_is("AWS::Lambda::Function", 1)


def test_lambda_runtime_with_matcher(simple_template):
    simple_template.has_resource_properties(
        "AWS::Lambda::Function", {
            "Runtime": Match.string_like_regexp("python")
            }
    )


def test_lambda_bucket_with_matchers(simple_template):
    simple_template.has_resource_properties(
        "AWS::IAM::Policy",
        Match.object_like(
            {
                "PolicyDocument": {
                    "Statement": [
                        {
                            "Resource": [
                                {
                                    "Fn::GetAtt": [
                                        Match.string_like_regexp("SimpleGBucket"),
                                        "Arn",
                                    ]
                                },
                                Match.any_value(),
                            ]
                        }
                    ]
                }
            }
        ),
    )


def test_lambda_actions_with_captors(simple_template):
    lambda_actions_captor = Capture()
    simple_template.has_resource_properties(
        "AWS::IAM::Policy",
        {"PolicyDocument": {"Statement": [{"Action": lambda_actions_captor}]}}
    )

    expected_actions = [
        "s3:GetBucket*",
        "s3:GetObject*",
        "s3:List*"
    ]

    assert sorted(lambda_actions_captor.as_array()) == sorted(expected_actions)


def test_bucket_props_with_snapshot(simple_template, snapshot):
    bucket_template = simple_template.find_resources("AWS::S3::Bucket")
    
    # Convertir le dict en JSON trié et indenté pour un snapshot stable
    bucket_json = json.dumps(bucket_template, indent=2, sort_keys=True)
    
    # Assertion snapshot
    snapshot.assert_match(bucket_json, "bucket_template_snapshot")
