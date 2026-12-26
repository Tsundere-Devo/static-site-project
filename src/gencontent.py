import os
from markdown_blocks import markdown_to_html_node
from pathlib import Path

def extract_title(markdown):
    lines = markdown.split("\n")
    for line in lines:
        if line.startswith("# "):
            line = line[2:]
            return line
    raise Exception("no header")

def generate_page(from_path, template_path, dest_path, basepath):
    print(f"Generating contents from {from_path} to {dest_path} using {template_path}")
    with open(from_path, "r") as file:
        path_contents = file.read()
    with open(template_path, "r") as file:
        template_contents = file.read() 
    node = markdown_to_html_node(path_contents)   
    html = node.to_html()
    title = extract_title(path_contents)
    new_title = template_contents.replace("{{ Title }}", title)
    new_content = new_title.replace("{{ Content }}", html)
    new_content = new_content.replace('href="/', f'href="{basepath}')
    new_content = new_content.replace('src="/', f'src="{basepath}')
    folder = os.path.dirname(dest_path)
    os.makedirs(folder, exist_ok= True)
    with open(dest_path, "w") as file:
        file.write(new_content)


def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):
    for name in os.listdir(dir_path_content):
        full_path = os.path.join(dir_path_content, name)
        dest = os.path.join(dest_dir_path, name)
        print(full_path)
        if os.path.isfile(full_path):
            dest = Path(dest).with_suffix(".html")
            generate_page(full_path, template_path, dest, basepath)
        else:
            generate_pages_recursive(full_path, template_path, dest, basepath)