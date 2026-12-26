import unittest
from textnode import TextNode, TextType
from inline_markdown import split_nodes_delimiter, extract_markdown_images, extract_markdown_links, split_nodes_image, split_nodes_link, text_to_textnodes


class Test_split_nodes_delimiter(unittest.TestCase):
    def test_for_tick(self):
        test_one = [TextNode("This `is` a test", TextType.TEXT)]
        self.assertEqual(split_nodes_delimiter(test_one, "`", TextType.CODE), [TextNode("This " , TextType.TEXT), TextNode("is", TextType.CODE), TextNode(" a test", TextType.TEXT)])

    def test_for_bold(self):
        test_two = [TextNode("This is **a** test", TextType.TEXT)]
        self.assertEqual(split_nodes_delimiter(test_two, "**", TextType.BOLD), [TextNode("This is ", TextType.TEXT), TextNode("a", TextType.BOLD), TextNode(" test", TextType.TEXT)])
   
    def test_missing_closing_delimiter(self):
        test_three = TextNode("This is **broken text", TextType.TEXT)
        with self.assertRaises(Exception):
            split_nodes_delimiter([test_three], "**", TextType.BOLD)

    def test_for_nontext(self):
        test_four = [TextNode("12**34", TextType.CODE)]
        self.assertEqual(split_nodes_delimiter(test_four, "**", TextType.BOLD), [TextNode("12**34", TextType.CODE)])

    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)
    
    def test_extract_markdown_links(self):
        matches = extract_markdown_links(
            "This is a [link](https://boot.dev)"
        )
        self.assertEqual([("link", "https://boot.dev")], matches)

    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode("second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"),
            ],
            new_nodes,
        )

    def test_split_link(self):
        node = TextNode(
            "This is text with an [link](https://i.imgur.com/zjjcJKZ.com) and another [second link](https://i.imgur.com/3elNhQu.com)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://i.imgur.com/zjjcJKZ.com"),
                TextNode(" and another ", TextType.TEXT),
                TextNode("second link", TextType.LINK, "https://i.imgur.com/3elNhQu.com"),
            ],
            new_nodes,
        )
    
    def test_text_to_textnodes(self):
        text= "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)" 
            
        new_nodes = text_to_textnodes(text)
        self.assertEqual(
            [
    TextNode("This is ", TextType.TEXT),
    TextNode("text", TextType.BOLD),
    TextNode(" with an ", TextType.TEXT),
    TextNode("italic", TextType.ITALIC),
    TextNode(" word and a ", TextType.TEXT),
    TextNode("code block", TextType.CODE),
    TextNode(" and an ", TextType.TEXT),
    TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
    TextNode(" and a ", TextType.TEXT),
    TextNode("link", TextType.LINK, "https://boot.dev"),
],
new_nodes

            
        )

