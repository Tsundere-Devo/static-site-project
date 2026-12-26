import unittest
from markdown_blocks import markdown_to_blocks, BlockType, block_to_block_type, markdown_to_html_node


class test_markdown_to_blocks(unittest.TestCase):

    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )
    
    def test_extra_blank_lines(self):
        md = "naruto\n\n\n\nkakashi"
        blocks = markdown_to_blocks(md)
        self.assertEqual(blocks, ["naruto", "kakashi"])

    def test_white_space_only_block(self):
        md = "pikachu\n\n   \n\nmewtwo"
        blocks = markdown_to_blocks(md)
        self.assertEqual(blocks, ["pikachu", "mewtwo"])

    def test_single_block(self):
        md = "dog\ncat\nfish"
        blocks = markdown_to_blocks(md)
        self.assertEqual(blocks, ["dog\ncat\nfish"])

    def test_for_surrounding_blanks(self):
        md = "\n\ndarkmagician\n\n"
        blocks = markdown_to_blocks(md)
        self.assertEqual(blocks, ["darkmagician"])

    def test_block_heading(self):
        self.assertEqual(block_to_block_type("# title"), BlockType.HEADING)

    def test_missing_heading_space(self):
        self.assertEqual(block_to_block_type("#title"), BlockType.PARAGRAPH)
    
    def test_ordered_list_skips_number(self):
        self.assertEqual(block_to_block_type("1. a\n3. b"), BlockType.PARAGRAPH)
    
    def test_ordered_list(self):
        self.assertEqual(block_to_block_type("1. Pikachu\n2. Mewtwo"), BlockType.ORDERED_LIST)
    
    def test_quote(self):
        self.assertEqual(block_to_block_type("> a\n> b"), BlockType.QUOTE)

    def test_code(self):
        self.assertEqual(block_to_block_type("``` this is code ```"), BlockType.CODE)

    def test_unordered_list(self):
        self.assertEqual(block_to_block_type("- mai\n- Tea\n- Alexis"), BlockType.UNORDERED_LIST)

    def test_code_multiline(self):
        self.assertEqual(block_to_block_type("```\n this is code\n```"), BlockType.CODE)


def test_paragraphs(self):
    md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""

    node = markdown_to_html_node(md)
    html = node.to_html()
    self.assertEqual(
        html,
        "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
    )


def test_codeblock(self):
    md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""

    node = markdown_to_html_node(md)
    html = node.to_html()
    self.assertEqual(
        html,
        "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
    )
        
if __name__ == "__main__":
    unittest.main()