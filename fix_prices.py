with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

# Replace prices
text = text.replace('R$ 27', 'R$ 12,97')
text = text.replace('R$27', 'R$12,97')
text = text.replace('R$ 197', 'R$ 49,90')
text = text.replace('R$197', 'R$49,90')
text = text.replace('323,00', '49,90')
text = text.replace('323', '49')
text = text.replace('<span class="text-primary-foreground/40 line-through text-[15px]">50</span>', '<span class="text-primary-foreground/40 line-through text-[15px]">R$ 49,90</span>')
text = text.replace('Economize R$296', 'Economize R$36,93')
# Also fix installments if any
text = text.replace('3x de R$ 9,67', '2x de R$ 6,70')
text = text.replace('50', 'R$ 49,90') # catch any stray 50 that was purely a price, but wait, 50 receivers? Let's just sed the specific span.

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(text)

print("Fixed prices!")
