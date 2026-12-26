from textnode import TextNode, TextType
import os, shutil
from gencontent import extract_title, generate_page, generate_pages_recursive


def copy(source, destination):
    for name in os.listdir(source):
  
        if os.path.isfile(os.path.join(source, name)):
            print(os.path.join(source, name))
            shutil.copy(os.path.join(source, name), destination)

        else:
            os.mkdir(os.path.join(destination, name))
            copy(os.path.join(source, name), os.path.join(destination, name))



def main():
    if os.path.exists("public"):
        shutil.rmtree("public")
    os.mkdir("public")
    copy("static", "public")
    generate_pages_recursive("content", "template.html", "public")




main()