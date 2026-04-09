import re, os

fpath = 'f:/Workspace/Arham/index.html'
with open(fpath, 'r', encoding='utf-8') as f:
    text = f.read()

# 1. Product Form Replacement
form_old = '''<div class="aform-group"><label class="aform-label">Emoji / Icon</label><input class="aform-input" id="pf-emoji" value="'+esc(d.emoji)+'" placeholder="💎" style="font-size:20px"></div>'''
form_new = '''<div class="aform-group"><label class="aform-label">Images (Unlimited)</label><input type="file" id="pf-images" accept="image/*" multiple style="padding:4px"><div id="pf-img-preview" style="display:flex;gap:4px;overflow-x:auto;margin-top:6px;max-width:100%">'+(d.images&&d.images.length?d.images.map(function(img){return '<img src="'+img+'" style="width:40px;height:40px;object-fit:cover;border-radius:2px">'}).join(''):'')+'</div></div>'''
text = text.replace(form_old, form_new)

# 2. saveProduct() Replacements
save_old = '''function saveProduct(){
  var name = (q('#pf-name')||{}).value||'';
  var cat  = (q('#pf-cat')||{}).value||'';
  var price = parseFloat((q('#pf-price')||{}).value)||0;
  if(!name||!cat||!price){alert('Please fill Name, Category, and Price.');return;}
  var hallmarks = [];
  qa('#product-form-box input[name=hallmark]:checked').forEach(function(cb){hallmarks.push(cb.value)});
  var data = {
    name: name,
    emoji: (q('#pf-emoji')||{}).value||'💎',
    category: cat,'''

save_new = '''
function resizeImagePromise(file, maxWidth) {
  return new Promise(function(resolve) {
    var reader = new FileReader();
    reader.onload = function(e) {
      var img = new Image();
      img.onload = function() {
        var canvas = document.createElement('canvas');
        var ctx = canvas.getContext('2d');
        var scale = maxWidth / img.width;
        if(scale > 1) scale = 1;
        canvas.width = img.width * scale;
        canvas.height = img.height * scale;
        ctx.drawImage(img, 0, 0, canvas.width, canvas.height);
        resolve(canvas.toDataURL('image/jpeg', 0.8));
      };
      img.src = e.target.result;
    };
    reader.readAsDataURL(file);
  });
}

async function saveProduct(){
  var name = (q('#pf-name')||{}).value||'';
  var cat  = (q('#pf-cat')||{}).value||'';
  var price = parseFloat((q('#pf-price')||{}).value)||0;
  if(!name||!cat||!price){alert('Please fill Name, Category, and Price.');return;}
  var hallmarks = [];
  qa('#product-form-box input[name=hallmark]:checked').forEach(function(cb){hallmarks.push(cb.value)});
  
  let tempBtn = q('.abtn-gold');
  if(tempBtn) { tempBtn.disabled = true; tempBtn.textContent = 'Saving...'; }
  
  var fileInput = q('#pf-images');
  var newImages = [];
  if(fileInput && fileInput.files.length > 0) {
    for(var i=0; i<fileInput.files.length; i++) {
        newImages.push(await resizeImagePromise(fileInput.files[i], 800));
    }
  }

  var existingImages = state.editingProduct ? (state.products.find(x=>x.id===state.editingProduct).images || []) : [];
  var finalImages = newImages.length > 0 ? newImages : existingImages;

  var data = {
    name: name,
    images: finalImages,
    category: cat,'''

text = text.replace(save_old, save_new)

# 3. productCardHTML Replacement
# Original: '<span style=\"font-size:72px;line-height:1;display:block;filter:drop-shadow(0 8px 20px rgba(26,18,9,.18))\">'+p.emoji+'</span>'+
card_new = "+(p.images&&p.images.length ? '<img src=\"'+p.images[0]+'\" style=\"width:100%;height:100%;object-fit:cover\">' : '<div style=\"font-size:12px;color:var(--text3);text-align:center;padding:20px;height:100%;display:flex;align-items:center;justify-content:center;\">No<br>Image</div>')+"
text = re.sub(r\"<span style='font-size:72px;.*?</span>\", \"\", text) # Clean potential mismatches if any
text = text.replace('<span style=\"font-size:72px;line-height:1;display:block;filter:drop-shadow(0 8px 20px rgba(26,18,9,.18))\">'+p.emoji+'</span>', card_new)


# 4. renderCatalogue table Replacement
# Original: '<span style=\"font-size:26px\">'+p.emoji+'</span>'+
tbl_new = "+(p.images&&p.images.length ? '<img src=\"'+p.images[0]+'\" style=\"width:40px;height:40px;object-fit:cover;border-radius:4px\">' : '<div style=\"width:40px;height:40px;background:#eee;border-radius:4px\"></div>')+"
text = text.replace("'<span style=\"font-size:26px\">'+p.emoji+'</span>'+", tbl_new)

# 5. Modal replacement
modally_old = "q('#modal-emoji').textContent = p.emoji;"
modally_new = "q('#modal-emoji').innerHTML = p.images&&p.images.length ? '<img id=\"modal-main-img\" src=\"'+p.images[0]+'\" style=\"max-height:300px;object-fit:contain;width:100%\">' : '';"
text = text.replace(modally_old, modally_new)

modally_thumbs_old = "q('#modal-thumbs').innerHTML = [p.emoji,'✨','💫'].map(function(e,i){\n    return '<div class=\"modal-thumb'+(i===0?' on':'')+'\">'+e+'</div>';\n  }).join('');"
modally_thumbs_new = """q('#modal-thumbs').innerHTML = (p.images||[]).map(function(img,i){
    return '<img src="'+img+'" class="modal-thumb'+(i===0?' on':'')+'" style="width:48px;height:48px;object-fit:cover;border:2px solid transparent;cursor:pointer;border-radius:4px" onclick="q(\\'#modal-main-img\\').src=\\''+img+'\\'; qa(\\'.modal-thumb\\').forEach(el=>el.classList.remove(\\'on\\')); this.classList.add(\\'on\\');">';
  }).join('');"""
text = text.replace(modally_thumbs_old, modally_thumbs_new)

# 6. Modal style update
text = text.replace('.modal-big-img{font-size:120px;line-height:1;display:block;filter:drop-shadow(0 12px 32px rgba(26,18,9,.15));transition:transform .4s}', '.modal-big-img{font-size:120px;line-height:1;display:block;transition:transform .4s; width:100%; display:flex; justify-content:center;}')

# 7. Add form preview listener
preview_listener = """
document.addEventListener('change', function(e) {
  if(e.target && e.target.id === 'pf-images') {
    var preview = document.getElementById('pf-img-preview');
    if(!preview) return;
    preview.innerHTML = '';
    for(var i=0; i<e.target.files.length; i++) {
      var reader = new FileReader();
      reader.onload = function(evt) {
        var img = document.createElement('img');
        img.src = evt.target.result;
        img.style = 'width:40px;height:40px;object-fit:cover;border-radius:2px;';
        preview.appendChild(img);
      }
      reader.readAsDataURL(e.target.files[i]);
    }
  }
});
"""
text = text.replace('//  INIT', preview_listener + '\n//  INIT')

# 8. Admin Button update issue in buildProductForm if any
btn_save_old = '<div style="margin-top:16px"><button class="abtn abtn-gold" onclick="saveProduct()">💾 Save Product</button></div>'
btn_save_new = '<div style="margin-top:16px"><button class="abtn abtn-gold" onclick="saveProduct()">Save Product</button></div>'
text = text.replace(btn_save_old, btn_save_new)

with open(fpath, 'w', encoding='utf-8') as f:
    f.write(text)
print('Execution success for adding logic.')
