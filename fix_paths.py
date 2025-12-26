
import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

base_url = "https://preview.colorlib.com/theme/ecoverde/"

# Replace href="css/..."
content = content.replace('href="css/', f'href="{base_url}css/')

# Replace src="images/..."
content = content.replace('src="images/', f'src="{base_url}images/')

# Replace src="js/..."
content = content.replace('src="js/', f'src="{base_url}js/')

# Replace url('images/...' and url(images/...)
content = content.replace("url('images/", f"url('{base_url}images/")
content = content.replace("url(images/", f"url({base_url}images/")

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Paths updated.")
