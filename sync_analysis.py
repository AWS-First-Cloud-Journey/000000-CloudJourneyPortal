#!/usr/bin/env python3

def analyze_modules():
    # Read English version
    with open('content/_index.md', 'r', encoding='utf-8') as f:
        en_content = f.read()
    
    # Read Vietnamese version  
    with open('content/_index.vi.md', 'r', encoding='utf-8') as f:
        vi_content = f.read()
    
    # Extract modules
    en_modules = {}
    vi_modules = {}
    
    # Parse English modules
    lines = en_content.split('\n')
    current_module = None
    for i, line in enumerate(lines):
        if line.startswith('+ [**') and '](' in line:
            module_name = line.split('**')[1]
            current_module = module_name
            en_modules[current_module] = []
        elif current_module and line.strip().startswith('- ['):
            en_modules[current_module].append(line.strip())
    
    # Parse Vietnamese modules
    lines = vi_content.split('\n')
    current_module = None
    for i, line in enumerate(lines):
        if line.startswith('+ [**') and '](' in line:
            module_name = line.split('**')[1]
            current_module = module_name
            vi_modules[current_module] = []
        elif current_module and line.strip().startswith('- ['):
            vi_modules[current_module].append(line.strip())
    
    # Compare modules
    print("=== MODULE COMPARISON ===")
    for en_module, en_workshops in en_modules.items():
        print(f"\n📁 {en_module}")
        print(f"   EN: {len(en_workshops)} workshops")
        
        # Find corresponding Vietnamese module
        vi_count = 0
        for vi_module, vi_workshops in vi_modules.items():
            if any(keyword in vi_module.lower() for keyword in en_module.lower().split()):
                vi_count = len(vi_workshops)
                break
        
        print(f"   VI: {vi_count} workshops")
        missing = len(en_workshops) - vi_count
        if missing > 0:
            print(f"   ❌ Missing: {missing} workshops")
        else:
            print(f"   ✅ Synced")

if __name__ == "__main__":
    analyze_modules()
