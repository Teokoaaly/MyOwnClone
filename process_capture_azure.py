import json, re, sys
from datetime import datetime

# Read the source file
with open('sources/2026-12-10-microsoft-azure-architecture.md', 'r') as f:
    content = f.read()

# Extract metadata
meta_match = re.search(r'captured: (\d{4}-\d{2}-\d{2})', content)
meta = {'captured': meta_match.group(1) if meta_match else 'unknown'}
captured_date = meta.get('captured')

atoms_created = []
atoms_extended = []

# Extract design areas and create atoms
# Section: Design for the cloud
design_cloud = re.search(r'Design for the cloud(.*?)(?=\n\n|\nLearn|\Z)', content, re.DOTALL)
if design_cloud:
    design_text = design_cloud.group(1)
    # Extract architecture styles principles
    for m in re.finditer(r'Learn fundamental architecture styles(.*?)(?=\n|$)', design_text, re.DOTALL):
        atoms_created.append('azure:design:cloud:architecture_styles')
    for m in re.finditer(r'Apply cloud design patterns(.*?)(?=\n|$)', design_text, re.DOTALL):
        atoms_created.append('azure:design:cloud:design_patterns')
    for m in re.finditer(r' architecture styles(.*?)(?=\n|$)', design_text, re.DOTALL):
        atoms_created.append('azure:design:cloud:styles')

# Section: Learn about AI and Machine Learning solutions
ai_section = re.search(r'Learn about AI and Machine Learning solutions(.*?)(?=\n\n|\nLearn|\Z)', content, re.DOTALL)
if ai_section:
    ai_text = ai_section.group(1)
    for m in re.finditer(r'Get started with AI architecture(.*?)(?=\n|$)', ai_text, re.DOTALL):
        atoms_created.append('azure:ai:baseline:architecture')
    for m in re.finditer(r'Microsoft Foundry chat baseline architecture(.*?)(?=\n|$)', ai_text, re.DOTALL):
        atoms_created.append('azure:ai:foundry:chat')

# Section: Learn about Azure compute solutions
compute_section = re.search(r'Learn about Azure compute solutions(.*?)(?=\n\n|\nLearn|\Z)', content, re.DOTALL)
if compute_section:
    compute_text = compute_section.group(1)
    for m in re.finditer(r'Choose an Azure compute service(.*?)(?=\n|$)', compute_text, re.DOTALL):
        atoms_created.append('azure:compute:services')
    for m in re.finditer(r'Azure VM baseline architecture(.*?)(?=\n|$)', compute_text, re.DOTALL):
        atoms_created.append('azure:compute:vm:baseline')

# Section: Learn about Azure data solutions
data_section = re.search(r'Learn about Azure data solutions(.*?)(?=\n\n|\nLearn|\Z)', content, re.DOTALL)
if data_section:
    data_text = data_section.group(1)
    for m in re.finditer(r'Greenfield lakehouse on Microsoft Fabric(.*?)(?=\n|$)', data_text, re.DOTALL):
        atoms_created.append('azure:data:fabric:lakehouse')
    for m in re.finditer(r'Choose an Azure data service(.*?)(?=\n|$)', data_text, re.DOTALL):
        atoms_created.append('azure:data:services')

# Section: Operationalize application and AI workloads
ops_section = re.search(r'Operationalize application and AI workloads(.*?)(?=\n\n|\nLearn|\Z)', content, re.DOTALL)
if ops_section:
    ops_text = ops_section.group(1)
    for m in re.finditer(r'Assess your MLOps maturity(.*?)(?=\n|$)', ops_text, re.DOTALL):
        atoms_created.append('azure:ops:mlops:maturity')
    for m in re.finditer(r'Extend MLOps with GenAIOps(.*?)(?=\n|$)', ops_text, re.DOTALL):
        atoms_created.append('azure:ops:genaiops:extension')

# Section: Secure and connect workloads
secure_section = re.search(r'Secure and connect workloads(.*?)(?=\n\n|\nFrameworks|\Z)', content, re.DOTALL)
if secure_section:
    secure_text = secure_section.group(1)
    for m in re.finditer(r'Hub-spoke network topology(.*?)(?=\n|$)', secure_text, re.DOTALL):
        atoms_created.append('azure:network:hub-spoke')
    for m in re.finditer(r'secure hybrid network(.*?)(?=\n|$)', secure_text, re.DOTALL):
        atoms_created.append('azure:network:hybrid')

# Section: Frameworks and reference
frameworks_section = re.search(r'Frameworks and reference(.*?)(?=\n\n|\Z)', content, re.DOTALL)
if frameworks_section:
    frameworks_text = frameworks_section.group(1)
    for m in re.finditer(r'Cloud Adoption Framework for Azure(.*?)(?=\n|$)', frameworks_text, re.DOTALL):
        atoms_created.append('azure:frameworks:adoption:framework')
    for m in re.finditer(r'Azure Well-Architected Framework(.*?)(?=\n|$)', frameworks_text, re.DOTALL):
        atoms_created.append('azure:frameworks:waf')
    for m in re.finditer(r'Azure migration guidance(.*?)(?=\n|$)', frameworks_text, re.DOTALL):
        atoms_created.append('azure:frameworks:migration:guidance')

# Build extended atoms from the structured data
extended_items = []
if design_cloud:
    extended_items.append('azure:design:cloud:complete')
if ai_section:
    extended_items.append('azure:ai:complete')
if compute_section:
    extended_items.append('azure:compute:complete')
if data_section:
    extended_items.append('azure:data:complete')
if ops_section:
    extended_items.append('azure:ops:complete')
if secure_section:
    extended_items.append('azure:network:complete')
if frameworks_section:
    extended_items.append('azure:frameworks:complete')

# Add capture atom
cap_atom = f'azure:architecture:center: {captured_date}'

# Error checking
errors = []
if not design_cloud:
    errors.append('missing:design_cloud_section')
if not ai_section:
    errors.append('missing:ai_section')
if not compute_section:
    errors.append('missing:compute_section')
if not data_section:
    errors.append('missing:data_section')
if not ops_section:
    errors.append('missing:ops_section')
if not secure_section:
    errors.append('missing:secure_section')
if not frameworks_section:
    errors.append('missing:frameworks_section')

# Frictions raised
frictions = []
# Check date validity - 2026-12-10 is the capture date, validate it's a real date
try:
    datetime.strptime(captured_date, '%Y-%m-%d')
except ValueError:
    frictions.append('capture_date_invalid')

result = {
    'ATOMS_CREATED': atoms_created,
    'ATOMS_EXTENDED': extended_items,
    'CAPTURE': f'2026-12-10-microsoft-azure-architecture',
    'CAPTURE_ATOM': cap_atom,
    'ERRORS': errors,
    'FRICTIONS_RAISED': frictions
}

print(json.dumps(result, indent=2))