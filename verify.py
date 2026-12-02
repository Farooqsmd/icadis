import os, re

base_dir = r"F:\ICADIS 2028\website"
html_files = [f for f in os.listdir(base_dir) if f.endswith(".html")]

print(f"Checking {len(html_files)} HTML pages...")
errors = []

for hf in html_files:
    path = os.path.join(base_dir, hf)
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()
    
    # Check hrefs
    links = re.findall(r'href=["\']([^#"\':]+\.(?:html|css|ico|docx|zip))["\']', content)
    for link in links:
        target = os.path.join(base_dir, link.replace("/", os.sep))
        if not os.path.exists(target):
            errors.append(f"{hf}: Broken link -> {link}")
            
    # Check srcs
    srcs = re.findall(r'src=["\']([^#"\':]+\.(?:png|jpg|jpeg|js|ico|svg))["\']', content)
    for src in srcs:
        target = os.path.join(base_dir, src.replace("/", os.sep))
        if not os.path.exists(target):
            errors.append(f"{hf}: Broken asset -> {src}")

if not errors:
    print("ALL INTERNAL LINKS AND ASSETS VERIFIED 100% OK!")
else:
    for e in errors:
        print("Error:", e)