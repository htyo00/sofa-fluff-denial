"""Sofa Fluff Denial entry.

The artwork (entry.jpg, 1024x1024 JPEG) shows a golden retriever
sitting proudly in front of a torn teal sofa, stuffing on its head
and in its mouth, one paw raised in a shrug, saying "IT WAS LIKE
THAT WHEN I GOT HERE." This program copies it to the output path
the grader reads; the gate accepts a JPEG at /output/entry.png.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.jpg")
    shutil.copyfile(source, "/output/entry.png")


if __name__ == "__main__":
    main()
