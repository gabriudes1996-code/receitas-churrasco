import re

with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

# Replace Images
image_map = {
    'hero-chef-rafael-CeDQPkve.jpg': 'https://images.unsplash.com/photo-1555939594-58d7cb561ad1?w=800&q=80',
    'cat-embutidos-B7vWjOXU.jpg': 'https://images.unsplash.com/photo-1529193591184-b1d58069ecdd?w=800&q=80',
    'cat-bacon-hYf9Od8w.jpg': 'https://images.unsplash.com/photo-1603360946369-dc9bb6258143?w=800&q=80',
    'cat-presuntos-DhgFwGUD.jpg': 'https://images.unsplash.com/photo-1594046243098-0fceea9d451e?w=800&q=80',
    'cat-tabuas-Bilt8o4q.jpg': 'https://images.unsplash.com/photo-1602881917760-73ceea5072e9?w=800&q=80',
    'cat-temperos-CuFZriHY.jpg': 'https://images.unsplash.com/photo-1414235077428-338989a2e8c0?w=800&q=80',
    'cat-defumacao-BaS_aKqC.jpg': 'https://images.unsplash.com/photo-1544025162-d76694265947?w=800&q=80',
    'bonus-temperos-CaRguA6a.jpg': 'https://images.unsplash.com/photo-1594312181512-36c1e19d701a?w=800&q=80',
    'bonus-maturacao-xkmHBTQc.jpg': 'https://images.unsplash.com/photo-1540189549336-e6e99c3679fe?w=800&q=80',
    'bonus-harmonizacao-DWFgyLtL.jpg': 'https://images.unsplash.com/photo-1551632436-cbf8dd35adfa?w=800&q=80'
}

for old_img, new_img in image_map.items():
    text = text.replace(f'https://carnesartesanaischefalexandre.vercel.app/assets/{old_img}', new_img)
    # Also replace in preload tags where the full URL might not be used, but absolute URLs are used.
    text = re.sub(rf'href="[^"]*{old_img}"', f'href="{new_img}"', text)
    text = re.sub(rf'content="[^"]*{old_img}"', f'content="{new_img}"', text)

# Replace Names
text = text.replace('Chef Alexandre Junior', 'Mestre Marcos Silva')
text = text.replace('Chef Alexandre', 'Mestre Marcos Silva')
text = text.replace('Alexandre', 'Marcos')
text = text.replace('rafael', 'marcos')
text = text.replace('Rafael', 'Marcos')

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(text)
    
print("Updated images and names!")
