import pytest
from ssml_parser import strip_ssml,SSMLNode,ssml_to_tree

def test_basic_ssml():
    assert strip_ssml("Hello Ananya")=="Hello Ananya"
def test_ssml_with_tags():
    assert strip_ssml("<speak>Hello Ananya</speak>")=="Hello Ananya"
def test_ssml_with_break():
    assert strip_ssml("<speak>Hello<break time='500ms'/>Ananya</speak>")=="Hello Ananya"
def test_ssml_with_nested_tags():
    assert strip_ssml("<speak>Hello<prosody rate='slow'> <emphasis>beautiful world</emphasis></prosody></speak>")=="Hello beautiful world"
def test_ssml_with_malformed_xml():
    ssml = "<speak>Hello<emphasis>world</speak>"

    assert strip_ssml(ssml) == ssml
def test_ssml_node_to_ssml():
    node=SSMLNode("text","Hello")
    assert node.to_ssml()=="Hello"

def test_ssml_node_with_break_to_ssml():
    node=SSMLNode("break",None,{"time":"500ms"})
    assert node.to_ssml()== '<break time="500ms"/>'

def test_to_ssml_emphasis():
    node = SSMLNode("emphasis", "Hello")

    assert node.to_ssml() == (
        '<emphasis level="strong">Hello</emphasis>'
    )


def test_to_ssml_prosody():
    node = SSMLNode(
        "prosody",
        "Hello",
        attrs={"rate": "slow"}
    )

    assert node.to_ssml() == (
        '<prosody rate="slow">Hello</prosody>'
    )


def test_to_ssml_paragraph():
    node = SSMLNode("p", "Hello")

    assert node.to_ssml() == "<p>Hello</p>"


def test_to_ssml_say_as():
    node = SSMLNode("say-as", "123")

    assert node.to_ssml() == (
        '<say-as interpret-as="characters">123</say-as>'
    )


def test_to_ssml_root():
    node = SSMLNode("root")
    node.children.append(SSMLNode("text", "Hello"))

    assert node.to_ssml() == "Hello"


def test_ssml_to_tree_plain_text():
    node = ssml_to_tree("Hello world")

    assert node.tag == "text"
    assert node.text == "Hello world"


def test_ssml_to_tree_basic_tag():
    node = ssml_to_tree(
        "<emphasis>Hello</emphasis>"
    )

    assert node.tag == "root"
    assert node.children[0].tag == "emphasis"
    assert node.children[0].text == "Hello"


def test_ssml_to_tree_nested_tags():
    node = ssml_to_tree(
        "<prosody rate='slow'>"
        "<emphasis>Hello</emphasis>"
        "</prosody>"
    )

    parent = node.children[0]
    child = parent.children[0]

    assert parent.tag == "prosody"
    assert child.tag == "emphasis"
    assert child.text == "Hello"


def test_ssml_to_tree_attributes():
    node = ssml_to_tree(
        '<prosody rate="slow">Hello</prosody>'
    )

    assert node.children[0].attrs == {"rate": "slow"}


def test_ssml_to_tree_malformed_xml():
    ssml = "<speak>Hello <emphasis>world</speak>"

    node = ssml_to_tree(ssml)

    assert node.tag == "text"
    assert node.text == ssml

def test_to_plain_text():
    node = SSMLNode("text", "Hello")

    assert node.to_plain_text() == "Hello"


def test_to_plain_text_with_nested_children():
    parent = SSMLNode("emphasis")
    parent.children.append(SSMLNode("text", "world"))

    assert parent.to_plain_text() == "world"


def test_to_plain_text_with_break():
    node = SSMLNode("break")

    assert node.to_plain_text() == " "

