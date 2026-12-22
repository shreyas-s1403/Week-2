def chunk_text(text, size, overlap):
    #Split text into fixed-size character chunks with overlap.
    if size <= 0:
        raise ValueError("size must be greater than 0.")
    if overlap < 0:
        raise ValueError("overlap cannot be negative.")
    if overlap >= size:
        raise ValueError("overlap must be smaller than size.")

    step = size - overlap
    return [text[start:start + size] for start in range(0, len(text), step)]

def main():
    text = "A" * 10000
    for size, overlap in [(1000, 0), (1000, 200), (500, 50)]:
        print(f"size={size}, overlap={overlap}: {len(chunk_text(text, size, overlap))} chunks")

if __name__ == "__main__":
    main()
