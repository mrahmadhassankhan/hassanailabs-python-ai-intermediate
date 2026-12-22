"""What Python gets from the command line: python argv.py "Hello there" 0.2"""
import sys

print(sys.argv)
prompt = sys.argv[1]
temperature = float(sys.argv[2])
print(f"prompt={prompt!r} temperature={temperature}")
