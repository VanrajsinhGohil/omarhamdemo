import re

fpath = 'f:/Workspace/Arham/index.html'
with open(fpath, 'r', encoding='utf-8') as f:
    text = f.read()

# 1. Nav Links & General texts
reps = {
    '<span>📸</span> Instagram': 'Instagram',
    '💬 WhatsApp Us': 'WhatsApp Us',
    '💬 WhatsApp Inquiry': 'WhatsApp Inquiry',
    '🏠 Home': 'Home',
    '💎 Catalogue': 'Catalogue',
    '📍 Contact': 'Contact',
    '📸 Instagram': 'Instagram',
    '<span class="search-ico">🔍</span>': '<span class="search-ico"></span>',
    '⚙️ Filters': 'Filters',
    '<span style="font-size:22px">💬</span> WhatsApp Us Now': 'WhatsApp Us Now',
    '<span style="font-size:30px">📸</span>': '',
    '<span style="font-size:26px">💬</span>': '',
    "ico:'🏅'": "ico:''",
    "ico:'💯'": "ico:''",
    "ico:'🤝'": "ico:''",
    "ico:'🚚'": "ico:''",
    "ico:'🔁'": "ico:''",
    "🏅 BIS Hallmarked": "BIS Hallmarked",
    "💯 916 Certified": "916 Certified",
    "✅ IGI Available": "IGI Available",
    "🔁 Easy Exchange": "Easy Exchange",
    '<div class="contact-ico">📍</div>': '<div class="contact-ico"></div>',
    '<div class="contact-ico">📞</div>': '<div class="contact-ico"></div>',
    '<div class="contact-ico">💬</div>': '<div class="contact-ico"></div>',
    '<div class="contact-ico">🕐</div>': '<div class="contact-ico"></div>',
    '📞 Call Now': 'Call Now',
    '💬 WhatsApp': 'WhatsApp',
    '<span class="map-ico">🗺️</span>': '',
    'style="background:#25D366;font-size:18px">💬</a>': 'style="background:#25D366;font-size:12px;font-weight:bold;color:white;display:flex;align-items:center;justify-content:center;">WA</a>',
    'style="background:linear-gradient(135deg,#833ab4,#fd1d1d);font-size:18px">📸</a>': 'style="background:linear-gradient(135deg,#833ab4,#fd1d1d);font-size:12px;font-weight:bold;color:white;display:flex;align-items:center;justify-content:center;">IG</a>',
    'style="background:var(--gold);font-size:18px">📞</a>': 'style="background:var(--gold);font-size:12px;font-weight:bold;color:white;display:flex;align-items:center;justify-content:center;">PH</a>',
    '⚙ Admin': 'Admin',
    '📦 Products': 'Products',
    '🗂️ Categories': 'Categories',
    '⚙️ Settings': 'Settings',
    '<span class="empty-ico">🔍</span>': ''
}

for k, v in reps.items():
    text = text.replace(k, v)

# Categories
text = re.sub(r"icon:'[^']+'", "icon:''", text)

# defaultProducts array replace emoji -> images
text = re.sub(r"emoji:'[^']+'", "images:[]", text)

text = re.sub(r"emoji:'[^']+'", "emoji:''", text) # Occasions
text = text.replace('style="background:\'+o.bg+\'">\'+o.emoji+\'</div>\'', 'style="background:\'+o.bg+\'"></div>\'')

text = text.replace("emoji: (q('#pf-emoji')||{}).value||'💎',", "images: state.editingProduct ? state.products.find(x=>x.id===state.editingProduct).images : [],")

# Emojis globally
for e in ['💎', '📿', '💍', '✨', '🔮', '⭕', '🔗', '🌟', '📍', '📞', '💬', '🗺️', '🏅', '💯', '✅', '🔁', '📦', '🗂️', '⚙️', '🔍', '📸', '🙏', '🔒']:
    text = text.replace(e, '')

with open(fpath, 'w', encoding='utf-8') as f:
    f.write(text)

print('Clean successful')
