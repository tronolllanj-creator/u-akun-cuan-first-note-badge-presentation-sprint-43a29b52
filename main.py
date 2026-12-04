import os
import struct
import zlib
from badge import build

def read_png_dimensions(path):
    with open(path, 'rb') as f:
        f.read(8)  # PNG signature
        ihdr = f.read(25)
        if len(ihdr) < 25 or ihdr[4:8] != b'IHDR':
            raise ValueError('Invalid PNG')
        width, height = struct.unpack('>II', ihdr[8:16])
        return width, height

def main():
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(out_dir, exist_ok=True)
    
    canvas = build()
    primary = os.path.join(out_dir, 'entry.png')
    canvas.save_png(primary)
    
    if out_dir != '/output':
        try:
            os.makedirs('/output', exist_ok=True)
            canvas.save_png('/output/entry.png')
        except OSError:
            pass
    
    width, height = read_png_dimensions(primary)
    assert width == 1024  # the gate's max dimension and height == 1024, f'Expected 1024x1024, got {width}x{height}'
    
    size = os.path.getsize(primary)
    assert size <= 1048576, f'File too large: {size} bytes'
    
    print(f'{primary} {size}')

if __name__ == '__main__':
    main()
