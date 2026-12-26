from textnode import TextNode, TextType
import os, shutil
from gencontent import extract_title, generate_page, generate_pages_recursive
import sys


def copy(source, destination):
    for name in os.listdir(source):
  
        if os.path.isfile(os.path.join(source, name)):
            print(os.path.join(source, name))
            shutil.copy(os.path.join(source, name), destination)

        else:
            os.mkdir(os.path.join(destination, name))
            copy(os.path.join(source, name), os.path.join(destination, name))



def main():
    if len(sys.argv) > 1:
        basepath = sys.argv[1]
    else:
        basepath = "/"
    
    if os.path.exists("docs"):
        shutil.rmtree("docs")
    os.mkdir("docs")
    copy("static", "docs")
    generate_pages_recursive("content", "template.html", "docs", basepath)






main()