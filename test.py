import os

os.environ["NUMBA_CACHE_DIR"] = os.path.expanduser("~/.numba_cache")

from rembg import remove
from PIL import Image
input_path = 'pai.jpg'
output_path = 'pai2.png'
inp = Image.open(input_path)
output = remove(inp)
output.save(output_path)
Image.open(output_path).show()