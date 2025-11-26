try:
    import requests
except ImportError:
    print("The 'requests' library is not installed. Please install it using 'pip install requests'.")
    exit()
import re

def decode_secret_message(doc_url):
    # Step 1: Retrieve the content of the document
    response = requests.get(doc_url)
    if response.status_code != 200:
        print("Error: Unable to fetch the document")
        return
    
    content = response.text

    # Step 2: Parse the data from the document
    pattern = r"(\d+)\s+(\d+)\s+(.)"
    matches = re.findall(pattern, content)

    # Step 3: Map characters to their grid positions
    grid = {}
    max_x, max_y = 0, 0
    for x, y, char in matches:
        x, y = int(x), int(y)
        grid[(x, y)] = char
        max_x, max_y = max(max_x, x), max(max_y, y)

    # Step 4: Create the 2D grid and fill with space characters
    output_grid = [[" " for _ in range(max_x + 1)] for _ in range(max_y + 1)]
    for (x, y), char in grid.items():
        output_grid[y][x] = char

    # Step 5: Print the grid
    for row in output_grid:
        print("".join(row))

# Example usage:
doc_url = "https://docs.google.com/document/d/e/2PACX-1vQGUck9HIFCyezsrBSnmENk5ieJuYwpt7YHYEzeNJkIb9OSDdx-ov2nRNReKQyey-cwJOoEKUhLmN9z/pub"
decode_secret_message(doc_url)
