import gzip
import struct
import zlib

record = struct.pack("<If", 42, 0.87)                # a little-endian unsigned int and a float: 8 bytes
print(len(record), record)
print(struct.unpack("<If", record))                   # back to numbers (floats keep 4-byte precision)

log = ("prompt=hi model=practice tokens=12\n" * 200).encode()
small = zlib.compress(log)
print(len(log), "->", len(small), "bytes with zlib")
with gzip.open("calls.log.gz", "wt", encoding="utf-8") as f:   # gzip: a compressed file, read like text
    f.write(log.decode())
with gzip.open("calls.log.gz", "rt", encoding="utf-8") as f:
    print(f.readline().strip())
