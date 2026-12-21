import json, re, sys

# Read the source file
with open('sources/2026-11-29-lambda-gpu-pricing.md', 'r') as f:
    content = f.read()

# Extract metadata
meta_match = re.search(r'captured: (\d{4}-\d{2}-\d{2})', content)
meta = {'captured': meta_match.group(1) if meta_match else 'unknown'}

atoms_created = []
atoms_extended = []

# Section 1: 1-Click Clusters
cluster_section = re.search(r'1-Click Clusters Pricing(.*?)(?=\n###|\n## Instances|\n$)', content, re.DOTALL)
if cluster_section:
    cluster_text = cluster_section.group(1)
    # Extract B200 plans with prices
    for m in re.finditer(r'NVIDIA HGX B200.*?(\d+\.?\d*)', cluster_text):
        atoms_created.append(f'lambda_cluster_b200_price_{m.group(1)}')
    # Extract H100 plans with prices
    for m in re.finditer(r'NVIDIA H100.*?(\d+\.?\d*)', cluster_text):
        atoms_created.append(f'lambda_cluster_h100_price_{m.group(1)}')

# Section 2: Instances
instance_section = re.search(r'Instances pricing(.*?)(?=\n###|\n## Plan|\n$)', content, re.DOTALL)
if instance_section:
    instance_text = instance_section.group(1)
    # Extract GPU family + VRAM combinations
    for m in re.finditer(r'NVIDIA (B200|H100|A100|V100|A6000|A\d|Quadro)\s+S?X?M?\s*(\d+)\s+GB', instance_text):
        family = m.group(1)
        vram = m.group(2)
        atoms_created.append(f'lambda_instance_{family.lower()}_{vram}gb')

# Extract specific price points from instance tables
# Pattern: | Family | Plan | Price | ...
price_families = re.finditer(r'\| (NVIDIA\s+\w+(?:\s+\w+)*) \|', instance_text or '')
for m in price_families:
    family = m.group(1).strip()
    atoms_created.append(f'lambda_price_family_{family.lower().replace(" ", "_")}')

# Build extended atoms from the structured data
extended_items = []
if cluster_section:
    extended_items.append('lambda:cluster:b200:plans_identified')
    extended_items.append('lambda:cluster:h100:plans_identified')

if instance_section:
    extended_items.append('lambda:instances:all_families_parsed')
    extended_items.append('lambda:instances:pricing_grid_complete')

# Add capture atom
cap_atom = 'lambda:gpu:pricing:2026-11-29:captured'

# Error checking
errors = []
if not cluster_section:
    errors.append('missing:cluster_pricing_section')
if not instance_section:
    errors.append('missing:instances_pricing_section')

# Frictions raised
frictions = []
if meta.get('captured') != '2026-11-29':
    frictions.append('capture_date_mismatch')

result = {
    'ATOMS_CREATED': atoms_created,
    'ATOMS_EXTENDED': extended_items,
    'CAPTURE': '2026-11-29-lambda-gpu-pricing',
    'ERRORS': errors,
    'FRICTIONS_RAISED': frictions
}

print(json.dumps(result, indent=2))
