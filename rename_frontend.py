import os

def rename_in_dir(directory):
    for root, dirs, files in os.walk(directory):
        for name in files:
            if name.endswith(('.ts', '.tsx', '.json', '.html')):
                filepath = os.path.join(root, name)
                with open(filepath, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                # Replace Hermes with Tiyazo
                new_content = content.replace('Hermes', 'Tiyazo')
                
                if new_content != content:
                    with open(filepath, 'w', encoding='utf-8') as f:
                        f.write(new_content)
                    print(f"Updated {filepath}")

rename_in_dir('apps/desktop/src')
rename_in_dir('apps/desktop/electron')
