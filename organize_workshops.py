#!/usr/bin/env python3
import json
import re

# Load workshop data
with open('workshop_data.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Define learning modules
modules = {
    "1. Explore AWS Services": {
        "keywords": ["create", "account", "console", "basic", "introduction", "getting started", "overview", "fundamentals", "explore", "first", "setup"],
        "workshops": []
    },
    "2. Migrate to AWS": {
        "keywords": ["migrate", "migration", "transfer", "move", "dms", "database migration", "server migration", "application migration", "hybrid"],
        "workshops": []
    },
    "3. Optimizing the system": {
        "keywords": ["optimize", "performance", "cost", "efficiency", "monitoring", "cloudwatch", "trusted advisor", "well-architected", "scaling"],
        "workshops": []
    },
    "4. Modernize the application": {
        "keywords": ["modernize", "serverless", "lambda", "api gateway", "microservices", "refactor", "cloud native"],
        "workshops": []
    },
    "5. Container services": {
        "keywords": ["container", "docker", "ecs", "eks", "fargate", "kubernetes", "ecr", "containerize"],
        "workshops": []
    },
    "6. Data & Analytics": {
        "keywords": ["data", "analytics", "redshift", "glue", "athena", "quicksight", "kinesis", "emr", "lake", "warehouse", "etl"],
        "workshops": []
    },
    "7. AI/ML service on AWS": {
        "keywords": ["ai", "ml", "machine learning", "artificial intelligence", "sagemaker", "bedrock", "rekognition", "comprehend", "textract", "polly", "lex", "translate", "transcribe"],
        "workshops": []
    },
    "8. FCJ Workforce Program": {
        "keywords": ["workforce", "training", "certification", "career", "skill", "fcj", "program"],
        "workshops": []
    }
}

# Function to categorize workshop
def categorize_workshop(title, url):
    title_lower = title.lower()
    url_lower = url.lower()
    
    scores = {}
    for module_name, module_info in modules.items():
        score = 0
        for keyword in module_info["keywords"]:
            if keyword in title_lower or keyword in url_lower:
                score += 1
        scores[module_name] = score
    
    # Return module with highest score, or None if no match
    if max(scores.values()) > 0:
        return max(scores, key=scores.get)
    return None

# Process workshops
uncategorized = []

for item in data:
    if 'URL' in item and 'Title' in item:
        url = item['URL']
        title = item['Title']
        
        # Skip if URL or title is empty/invalid
        if not url or not title or url == 'nan' or title == 'nan':
            continue
            
        category = categorize_workshop(title, url)
        
        workshop_info = {
            "title": title,
            "url": url,
            "index": item.get('Index', ''),
            "repo": item.get('Repo Name', ''),
            "translated": item.get('Translated', 'No')
        }
        
        if category:
            modules[category]["workshops"].append(workshop_info)
        else:
            uncategorized.append(workshop_info)

# Generate markdown output
output = "# AWS Learning Path - Lộ trình học AWS\n\n"
output += "Được tổ chức theo 8 module học tập từ cơ bản đến nâng cao:\n\n"

for module_name, module_info in modules.items():
    workshops = module_info["workshops"]
    output += f"## {module_name}\n"
    output += f"**Số lượng workshop: {len(workshops)}**\n\n"
    
    if workshops:
        for i, workshop in enumerate(workshops, 1):
            index = f"({workshop['index']}) " if workshop['index'] else ""
            translated = " ✅" if workshop['translated'] == 'Yes' else " ⏳"
            output += f"{i}. {index}[{workshop['title']}]({workshop['url']}){translated}\n"
    else:
        output += "*Chưa có workshop nào được phân loại vào module này*\n"
    
    output += "\n"

# Add uncategorized workshops
if uncategorized:
    output += "## Workshops chưa được phân loại\n"
    output += f"**Số lượng: {len(uncategorized)}**\n\n"
    for i, workshop in enumerate(uncategorized, 1):
        index = f"({workshop['index']}) " if workshop['index'] else ""
        translated = " ✅" if workshop['translated'] == 'Yes' else " ⏳"
        output += f"{i}. {index}[{workshop['title']}]({workshop['url']}){translated}\n"

# Save to file
with open('aws_learning_path.md', 'w', encoding='utf-8') as f:
    f.write(output)

# Print summary
print("=== TỔNG KẾT PHÂN LOẠI WORKSHOP ===")
total_categorized = 0
for module_name, module_info in modules.items():
    count = len(module_info["workshops"])
    total_categorized += count
    print(f"{module_name}: {count} workshops")

print(f"\nChưa phân loại: {len(uncategorized)} workshops")
print(f"Tổng cộng: {total_categorized + len(uncategorized)} workshops")
print(f"\nKết quả đã được lưu vào file: aws_learning_path.md")
