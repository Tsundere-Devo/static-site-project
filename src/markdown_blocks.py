from enum import Enum
from inline_markdown import text_to_textnodes
from textnode import text_node_to_html_node, TextNode, TextType
from htmlnode import ParentNode


def markdown_to_blocks(markdown):
    sections = markdown.split("\n\n")
    clean_markdown = []
    for section in sections:
        stripped = section.strip()
        if stripped != "":
            clean_markdown.append(stripped)
    return clean_markdown


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"

def block_to_block_type(block):
    for count in range(1, 7):
        prefix = "#" * count + " "
        if block.startswith(prefix):
            return BlockType.HEADING
    
    if block.startswith("```") and block.endswith("```"):
        return BlockType.CODE
    
    lines = block.split("\n")
    all_greater = True
    for line in lines:
        if not line.startswith(">"):
            all_greater = False
    if all_greater:
        return BlockType.QUOTE
    
    all_dashes = True
    for line in lines:
        if not line.startswith("- "):
            all_dashes = False
    if all_dashes:
        return BlockType.UNORDERED_LIST

    counter = 1
    passed = True
    for line in lines:
        expected = str(counter) + ". "
        if not line.startswith(expected):
            passed = False
        counter += 1
    if passed:
        return BlockType.ORDERED_LIST

    return BlockType.PARAGRAPH


def markdown_to_html_node(markdown):
    pieces = markdown_to_blocks(markdown)
    result = []
    for piece in pieces:
        node = block_to_html_node(piece)
        result.append(node)
    return ParentNode("div", result)




def text_to_children(text: str) -> list:
    text_nodes = text_to_textnodes(text)
    result = []
    for text_node in text_nodes:
        result.append(text_node_to_html_node(text_node))
    return result


def paragraph_to_html_node(block):
    one_line = " ".join(block.split("\n"))
    kids = text_to_children(one_line)
    return ParentNode("p", kids)


def heading_to_html_node(block):
    count = 0
    for char in block:
        if char == "#":
            count += 1 
        else:
            break
    text = block[count + 1:]
    children = text_to_children(text)
    return ParentNode(f"h{count}", children)


def code_to_html_node(block):
    text = block[4:-3]
    node = TextNode(text, TextType.TEXT)
    html = text_node_to_html_node(node)
    inner = ParentNode("code", [html])
    outer = ParentNode("pre", [inner])
    return outer


def quote_to_html_node(block):
    split_lines = block.split("\n")
    cleaned = []
    for line in split_lines:
        cleaned.append(line.lstrip(">").strip())
    single_line = " ".join(cleaned)
    children = text_to_children(single_line)
    return ParentNode("blockquote", children)

def ulist_to_html_node(block):
    lines = block.split("\n")
    result = []
    for line in lines:
        text = line[2:]
        kids = text_to_children(text)
        result.append(ParentNode("li", kids))
    return ParentNode("ul", result)    
    

def olist_to_html_node(block):
    lines = block.split("\n")
    result = []
    for line in lines:
        parts = line.split(". ", 1)
        text = parts[1]
        kids = text_to_children(text)
        result.append(ParentNode("li", kids))
    return ParentNode("ol", result)   

def block_to_html_node(block):
    kind = block_to_block_type(block)

    if kind == BlockType.PARAGRAPH:
        return paragraph_to_html_node(block)

    if kind == BlockType.HEADING:
        return heading_to_html_node(block)
    
    if kind == BlockType.CODE:
        return code_to_html_node(block)

    if kind == BlockType.QUOTE:
        return quote_to_html_node(block)

    if kind == BlockType.UNORDERED_LIST:
        return ulist_to_html_node(block)

    if kind == BlockType.ORDERED_LIST:
        return olist_to_html_node(block)

    raise ValueError("unknown block type")
