from textnode import TextNode, TextType
import re 

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    result = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            result.append(node)
            continue
        new_nodes = node.text.split(delimiter)
        if len(new_nodes) % 2 != 1:
            raise ValueError("invalid markdown: unclosed delimiter")
        for i in range(len(new_nodes)):
            if i % 2 == 0:
                result.append(TextNode(new_nodes[i], TextType.TEXT))
            else:
                result.append(TextNode(new_nodes[i], text_type))
    return result


def extract_markdown_images(text):
    matches = re.findall(r"!\[(.*?)\]\((.*?)\)", text)
    return matches

def extract_markdown_links(text):
    matches = re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return matches

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    result = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            result.append(node)
            continue
        images = extract_markdown_images(node.text)
        if len(images) == 0:
            result.append(node)
            continue
        remaining = node.text
        for alt, url in images:
            sections = remaining.split(f"![{alt}]({url})", 1)
            if sections[0] != "":
                result.append(TextNode(sections[0], TextType.TEXT))
            remaining = sections[1]
            result.append(TextNode(alt, TextType.IMAGE, url))
        if remaining != "":
            result.append(TextNode(remaining, TextType.TEXT))

    return result        



def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    result = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            result.append(node)
            continue
        links = extract_markdown_links(node.text)
        if len(links) == 0:
            result.append(node)
            continue
        remaining = node.text
        for alt, url in links:
            sections = remaining.split(f"[{alt}]({url})", 1)
            if sections[0] != "":
                result.append(TextNode(sections[0], TextType.TEXT))
            remaining = sections[1]
            result.append(TextNode(alt, TextType.LINK, url))
        if remaining != "":
            result.append(TextNode(remaining, TextType.TEXT))

    return result        

def text_to_textnodes(text):
    nodes = [TextNode(text, TextType.TEXT)]
    nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)
    return nodes
