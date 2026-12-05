"""The World Today - Saturday 5 December 2026 (news-image-20261205).

Copies the pre-rendered front page (entry.png, drawn with PIL in the build
session) to the grader output directory. Standard library only: the Pillow
import below is guarded, because the grader container has no Pillow and an
unguarded import would fail the run. When Pillow happens to be available
the image is validated (open + verify + size check) before it is copied;
when it is not, the file is copied straight across with shutil.
"""
import os
import shutil

try:
    from PIL import Image as _Image
    HAVE_PIL = True
except ImportError:
    HAVE_PIL = False

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    src = os.path.join(HERE, "entry.png")
    os.makedirs(OUT, exist_ok=True)
    dest = os.path.join(OUT, "entry.png")
    if HAVE_PIL:
        with _Image.open(src) as im:
            im.verify()
        with _Image.open(src) as im:
            if im.size != (1024, 1024):
                raise ValueError("entry.png is not 1024x1024")
    shutil.copyfile(src, dest)


if __name__ == "__main__":
    main()
