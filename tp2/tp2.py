from PIL import Image
import os
import copy

def load_image(path):
    img = Image.open(path)
    img = img.convert("RGB")
    pixels = img.load()
    width, height = img.size
    matrix = [[[pixels[x, y][0], pixels[x, y][1], pixels[x, y][2]] for x in range(width)] for y in range(height)]
    return matrix, width, height

def cut_image(matrix, x1, y1, x2, y2):
    new = []
    for y in range(y1, y2):
        row = []
        for x in range(x1, x2):
            row.append(matrix[y][x])
        new.append(row)
    return new

def save_image(matrix, name):
    h = len(matrix)
    if h == 0:
        raise ValueError("Empty matrix: no rows to save.")
    w = len(matrix[0])
    if w == 0:
        raise ValueError("Empty matrix: no columns to save.")
    img = Image.new("RGB", (w, h))
    for y in range(h):
        for x in range(w):
            img.putpixel((x, y), tuple(matrix[y][x]))
    img.save(name)
    return img

def open_image_to_matrix(path):
    img = Image.open(path)
    img = img.convert("RGB")
    pixels = img.load()
    w, h = img.size
    matrix = [[[pixels[x, y][0], pixels[x, y][1], pixels[x, y][2]] for x in range(w)] for y in range(h)]
    return matrix

def eqm(img1, img2):
    h = len(img1)
    w = len(img1[0])
    total = 0
    for y in range(h):
        for x in range(w):
            for c in range(3):
                total += (img1[y][x][c] - img2[y][x][c]) ** 2
    return total / (h * w * 3)

def histogram_equalization(matrix):
    h = len(matrix)
    w = len(matrix[0])
    result = [[[0, 0, 0] for _ in range(w)] for _ in range(h)]
    for c in range(3):
        hist = [0] * 256
        for y in range(h):
            for x in range(w):
                hist[matrix[y][x][c]] += 1
        cum = [0] * 256
        cum[0] = hist[0]
        for i in range(1, 256):
            cum[i] = cum[i - 1] + hist[i]
        total_pixels = h * w
        for i in range(256):
            cum[i] = int((cum[i] / total_pixels) * 255)
        for y in range(h):
            for x in range(w):
                result[y][x][c] = cum[matrix[y][x][c]]
    return result

def mean_filter(matrix):
    h = len(matrix)
    w = len(matrix[0])
    result = copy.deepcopy(matrix)
    for y in range(1, h-1):
        for x in range(1, w-1):
            for c in range(3):
                s = 0
                for dy in [-1, 0, 1]:
                    for dx in [-1, 0, 1]:
                        s += matrix[y+dy][x+dx][c]
                result[y][x][c] = s // 9
    return result

def gaussian_filter(matrix):
    mask = [[1, 2, 1],
            [2, 4, 2],
            [1, 2, 1]]
    h = len(matrix)
    w = len(matrix[0])
    result = copy.deepcopy(matrix)
    for y in range(1, h-1):
        for x in range(1, w-1):
            for c in range(3):
                s = 0
                for dy in range(3):
                    for dx in range(3):
                        s += matrix[y+dy-1][x+dx-1][c] * mask[dy][dx]
                result[y][x][c] = int(s / 16)
    return result

def median_filter(matrix):
    h = len(matrix)
    w = len(matrix[0])
    result = copy.deepcopy(matrix)
    for y in range(1, h-1):
        for x in range(1, w-1):
            for c in range(3):
                neighbors = []
                for dy in [-1, 0, 1]:
                    for dx in [-1, 0, 1]:
                        neighbors.append(matrix[y+dy][x+dx][c])
                neighbors.sort()
                result[y][x][c] = neighbors[len(neighbors) // 2]
    return result

def min_filter(matrix):
    h = len(matrix)
    w = len(matrix[0])
    result = copy.deepcopy(matrix)
    for y in range(1, h-1):
        for x in range(1, w-1):
            for c in range(3):
                neighbors = [matrix[y+dy][x+dx][c] for dy in [-1, 0, 1] for dx in [-1, 0, 1]]
                result[y][x][c] = min(neighbors)
    return result

def max_filter(matrix):
    h = len(matrix)
    w = len(matrix[0])
    result = copy.deepcopy(matrix)
    for y in range(1, h-1):
        for x in range(1, w-1):
            for c in range(3):
                neighbors = [matrix[y+dy][x+dx][c] for dy in [-1, 0, 1] for dx in [-1, 0, 1]]
                result[y][x][c] = max(neighbors)
    return result

matrix, w, h = load_image("Cuba.tif")

x1, y1, x2, y2 = 500, 1800, 800, 2100

print("Image size:", w, h)
x1 = max(0, x1)
y1 = max(0, y1)
x2 = min(w, x2)
y2 = min(h, y2)

if x2 <= x1 or y2 <= y1:
    raise ValueError(f"Invalid crop coordinates: ({x1}, {y1}), ({x2}, {y2})")

print("Clamped cut coords:", x1, y1, x2, y2)

cut = cut_image(matrix, x1, y1, x2, y2)

formats = ["png", "bmp", "jpeg", "gif", "tiff"]
for ext in formats:
    filename = f"cut.{ext}"
    save_image(cut, filename)

save_image(cut, "cut.png")

original_cut = cut

print(f"Original cut size: {len(original_cut[0])}x{len(original_cut)} pixels")

print("\nComparing saved images with original cut image:\n")
for ext in formats:
    filename = f"cut.{ext}"
    loaded_matrix = open_image_to_matrix(filename)
    if len(loaded_matrix) != len(original_cut) or len(loaded_matrix[0]) != len(original_cut[0]):
        print(f"{filename}: Size mismatch, skipping EQM")
        continue
    error = eqm(original_cut, loaded_matrix)
    size_bytes = os.path.getsize(filename)
    print(f"{filename}: Size = {size_bytes} bytes, EQM = {error:.2f}")

equalized = histogram_equalization(cut)
save_image(equalized, "equalized.png")

meaned = mean_filter(cut)
gaussed = gaussian_filter(cut)
medianed = median_filter(cut)
maxed = max_filter(cut)

save_image(meaned, "mean.png")
save_image(gaussed, "gaussian.png")
save_image(medianed, "median.png")
save_image(maxed, "max.png")
