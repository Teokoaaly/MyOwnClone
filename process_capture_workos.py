import json, re, sys
from datetime import datetime

# Read the source file
with open('sources/2026-12-10-workos-pricing.md', 'r') as f:
    content = f.read()

# Extract metadata
meta_match = re.search(r'captured: (\d{4}-\d{2}-\d{2})', content)
meta = {'captured': meta_match.group(1) if meta_match else 'unknown'}
captured_date = meta.get('captured')

atoms_created = []
atoms_extended = []

# --- Section: Pay as you go / Pricing tiers ---
# Pattern: "Up to 1 million users Free / Per additional 1M users $2,500 / mo"
paw_section = re.search(r'Pay as you go(.*?)(?=\nAnnual|\nEstimate|\n$)', content, re.DOTALL)
if paw_section:
    paw_text = paw_section.group(1)
    # Extract the pricing line
    for m in re.finditer(r'Up to 1 million users Free(.*?)(?=\n[A-Z]|$)', paw_text, re.DOTALL):
        atoms_created.append('workos:pricing:paygo:1m_free')
    for m in re.finditer(r'Per additional 1M users \$(\d+(?:\.\d+)?)\s*/\s*mo', paw_text):
        atoms_created.append(f'workos:pricing:paygo:price_{m.group(1)}')
    for m in re.finditer(r'First 1 million active users free', paw_text):
        atoms_created.append('workos:pricing:paygo:free_first_1m')

# Annual Credits section
ann_section = re.search(r'Annual Credits(.*?)(?=\nWhy|\nSupport|\n$)', content, re.DOTALL)
if ann_section:
    ann_text = ann_section.group(1)
    atoms_created.append('workos:pricing:annual:credits')
    atoms_created.append('workos:pricing:annual:prepay_discounts')
    atoms_created.append('workos:pricing:annual:9999_uptime_sla')
    atoms_created.append('workos:pricing:annual:guided_migration')
    atoms_created.append('workos:pricing:annual:dedicated_slack')

# --- Section: AuthKit ---
authkit_section = re.search(r'AuthKit(.*?)(?=\n[A-Z]|Pricing|Frequently|\n$)', content, re.DOTALL)
if authkit_section:
    authkit_text = authkit_section.group(1)
    atoms_created.append('workos:authkit:description')
    atoms_created.append('workos:authkit:social_auth')
    atoms_created.append('workos:authkit:mfa')
    atoms_created.append('workos:authkit:rbac')
    atoms_created.append('workos:authkit:magic_auth')
    atoms_created.append('workos:authkit:password_verification')
    atoms_created.append('workos:authkit:email_verification')
    atoms_created.append('workos:authkit:jit_provisioning')
    atoms_created.append('workos:authkit:biometric_passkey')

# --- Section: SSO ---
sso_section = re.search(r'Single Sign-On(.*?)(?=\nDirectory|\nAudit|\nRadar|\n$)', content, re.DOTALL)
if sso_section:
    sso_text = sso_section.group(1)
    atoms_created.append('workos:sso:description')
    atoms_created.append('workos:sso:saml')
    atoms_created.append('workos:sso:oidc')
    atoms_created.append('workos:sso:enterprise_ssO')

# SSO Pricing pricing
sso_pricing_section = re.search(r'Single Sign-On Pricing(.*?)(?=\nDirectory Sync|\nAudit|\n$)', content, re.DOTALL)
if sso_pricing_section:
    sso_p_text = sso_pricing_section.group(1)
    for m in re.finditer(r'1-15 \$(\d+)\s*ea\s*(16-30|\n)', sso_p_text):
        atoms_created.append(f'workos:sso_pricing:tier_{m.group(1)}')
    for m in re.finditer(r'16-30\s+20\s+off\s+\$(\d+)\s*ea', sso_p_text):
        atoms_created.append(f'workos:sso_pricing:tier_16-30_{m.group(1)}')
    for m in re.finditer(r'31-50\s+36\s+off\s+\$(\d+)\s*ea', sso_p_text):
        atoms_created.append(f'workos:sso_pricing:tier_31-50_{m.group(1)}')
    for m in re.finditer(r'51-100\s+48\s+off\s+\$(\d+)\s*ea', sso_p_text):
        atoms_created.append(f'workos:sso_pricing:tier_51-100_{m.group(1)}')

# --- Section: Directory Sync ---
ds_section = re.search(r'Directory Sync(.*?)(?=\nAudit Logs|\nRadar|\n$)', content, re.DOTALL)
if ds_section:
    ds_text = ds_section.group(1)
    atoms_created.append('workos:directory-sync:description')
    atoms_created.append('workos:directory-sync:provisioning')
    atoms_created.append('workos:directory-sync:deprovisioning')
    atoms_created.append('workos:directory-sync:role-mapping')

# Directory Sync Pricing
ds_pricing_section = re.search(r'Directory Sync Pricing(.*?)(?=\nAudit Logs|\nRadar|\n$)', content, re.DOTALL)
if ds_pricing_section:
    ds_p_text = ds_pricing_section.group(1)
    for m in re.finditer(r'1-15 \$(\d+)\s*ea\s*(16-30|\n)', ds_p_text):
        atoms_created.append(f'workos:ds_pricing:tier_{m.group(1)}')
    for m in re.finditer(r'16-30\s+20\s+off\s+\$(\d+)\s*ea', ds_p_text):
        atoms_created.append(f'workos:ds_pricing:tier_16-30_{m.group(1)}')
    for m in re.finditer(r'31-50\s+36\s+off\s+\$(\d+)\s*ea', ds_p_text):
        atoms_created.append(f'workos:ds_pricing:tier_31-50_{m.group(1)}')
    for m in re.finditer(r'51-100\s+48\s+off\s+\$(\d+)\s*ea', ds_p_text):
        atoms_created.append(f'workos:ds_pricing:tier_51-100_{m.group(1)}')

# --- Section: Audit Logs ---
audit_section = re.search(r'Audit Logs(.*?)(?=\nRadar|\nCustom|\n$)', content, re.DOTALL)
if audit_section:
    audit_text = audit_section.group(1)
    atoms_created.append('workos:audit:siem-connections')
    atoms_created.append('workos:audit:event-retention')
    # SIEM connections price
    for m in re.finditer(r'SIEM connections \$(\d+)\s*/\s*mo', audit_text):
        atoms_created.append(f'workos:audit:siem_{m.group(1)}')
    # Event retention price
    for m in re.finditer(r'Event Retention \$(\d+)\s*/\s*mo\s*per\s*million\s*events', audit_text):
        atoms_created.append(f'workos:audit:retention_{m.group(1)}')

# --- Section: Radar ---
radar_section = re.search(r'Radar(.*?)(?=\nCustom Domain|\n$)', content, re.DOTALL)
if radar_section:
    radar_text = radar_section.group(1)
    atoms_created.append('workos:radar:description')
    atoms_created.append('workos:radar:bot-fraud-protection')
    atoms_created.append('workos:radar:realtime-protection')

# Radar Pricing
radar_pricing_section = re.search(r'Radar Pricing(.*?)(?=\nCustom Domain|\n$)', content, re.DOTALL)
if radar_pricing_section:
    radar_p_text = radar_pricing_section.group(1)
    for m in re.finditer(r'1K checks per month Free', radar_p_text):
        atoms_created.append('workos:radar_pricing:free_1k')
    for m in re.finditer(r'Per 50k checks \$(\d+)\s*/\s*mo', radar_p_text):
        atoms_created.append(f'workos:radar_pricing:per_50k_{m.group(1)}')

# --- Section: Custom Domain ---
cd_section = re.search(r'Custom Domain(.*?)(?=\nFrequently|\n$)', content, re.DOTALL)
if cd_section:
    cd_text = cd_section.group(1)
    atoms_created.append('workos:custom-domain:description')
    atoms_created.append('workos:custom-domain:authkit-domain')
    atoms_created.append('workos:custom-domain:admin-portal-domain')
    atoms_created.append('workos:custom-domain:email-sender')

# Custom Domain Pricing
cd_pricing_section = re.search(r'Custom Domain Pricing(.*?)(?=\nFrequently|\n$)', content, re.DOTALL)
if cd_pricing_section:
    cd_p_text = cd_pricing_section.group(1)
    for m in re.finditer(r'\$(\d+)\s*/\s*mo', cd_p_text):
        atoms_created.append(f'workos:custom-domain_price_{m.group(1)}')

# --- Section: Support SLAs ---
support_section = re.search(r'Support SLAs(.*?)(?=\nWhy|\n$)', content, re.DOTALL)
if support_section:
    sup_text = support_section.group(1)
    atoms_created.append('workos:support:email')
    atoms_created.append('workos:support:in-dashboard')
    atoms_created.append('workos:support:api-status')
    atoms_created.append('workos:support:docs_apps')
    atoms_created.append('workos:support:scale:video-calls')
    atoms_created.append('workos:support:scale:private-slack')
    atoms_created.append('workos:support:scale:technical-onboarding')
    atoms_created.append('workos:support:enterprise:dedicated-manager')
    atoms_created.append('workos:support:enterprise:quarterly-review')
    atoms_created.append('workos:support:enterprise:user-config')
    atoms_created.append('workos:support:enterprise:24x7x365')

# --- Build extended atoms ---
extended_items = []
# Pay as you go
if paw_section:
    extended_items.append('workos:pricing:paygo:complete')
# Annual Credits
if ann_section:
    extended_items.append('workos:pricing:annual:complete')
# AuthKit
if authkit_section:
    extended_items.append('workos:authkit:complete')
# SSO
if sso_section:
    extended_items.append('workos:sso:complete')
# Directory Sync
if ds_section:
    extended_items.append('workos:directory-sync:complete')
# Audit Logs
if audit_section:
    extended_items.append('workos:audit:complete')
# Radar
if radar_section:
    extended_items.append('workos:radar:complete')
# Custom Domain
if cd_section:
    extended_items.append('workos:custom-domain:complete')
# Support SLAs
if support_section:
    extended_items.append('workos:support:complete')

# Add capture atom
cap_atom = f'workos:pricing:captured:{captured_date}'

# Error checking
errors = []
# Check that we found the main sections
if not paw_section:
    errors.append('missing:pay_as_you_go_section')
if not ann_section:
    errors.append('missing:annual_credits_section')
if not authkit_section:
    errors.append('missing:authkit_section')
if not sso_section:
    errors.append('missing:sso_section')
if not ds_section:
    errors.append('missing:directory-sync_section')
if not audit_section:
    errors.append('missing:audit-logs-section')
if not radar_section:
    errors.append('missing:radar-section')
if not cd_section:
    errors.append('missing:custom-domain-section')
if not support_section:
    errors.append('missing:support-slas-section')

# Frictions raised
frictions = []

# Check date validity
try:
    datetime.strptime(captured_date, '%Y-%m-%d')
except ValueError:
    frictions.append('capture_date_invalid')

# Friction: pricing tier complexity
frictions.append('workos:pricing:tier-complexity:48-tier-jump')

# Friction: enterprise sales required for scale
frictions.append('workos:pricing:enterprise-sales-required')

# Friction: per-connection counting model may not align with all customers
frictions.append('workos:pricing:per-connection-model')

# Friction: annual credits require sales call, not self-serve
frictions.append('workos:pricing:annual-requires-call')

# Build result
result = {
    'ATOMS_CREATED': atoms_created,
    'ATOMS_EXTENDED': extended_items,
    'CAPTURE': f'2026-12-10-workos-pricing',
    'CAPTURE_ATOM': cap_atom,
    'ERRORS': errors,
    'FRICTIONS_RAISED': frictions
}

print(json.dumps(result, indent=2))
