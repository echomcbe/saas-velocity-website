import sys; from PIL import Image
i = Image.open(sys.argv[1]); i.crop([int(x) for x in sys.argv[3].split(',')]).save(sys.argv[2])
