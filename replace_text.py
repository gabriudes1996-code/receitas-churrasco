import re
from bs4 import BeautifulSoup

with open("original_site_fixed.html", "r", encoding="utf-8") as f:
    html = f.read()

soup = BeautifulSoup(html, "html.parser")

# Replace Title
if soup.title:
    soup.title.string = "O Maior Livro Digital de Receitas para Churrasco"

# Replace Top Banner text
banner = soup.find(string=re.compile("Oferta promocional encerra em"))
if banner:
    banner.replace_with("OFERTA ESPECIAL DE DIA DOS PAIS encerra em ")

# Replace Hero H1
h1 = soup.find("h1")
if h1:
    h1.clear()
    h1.append("O MAIOR LIVRO DIGITAL DE ")
    span = soup.new_tag("span", attrs={"class": "text-gold-gradient"})
    span.string = "RECEITAS PARA CHURRASCO"
    h1.append(span)

# Hero paragraph
hero_p = soup.find("p", string=re.compile("Aprenda"))
if hero_p is None:
    # try looking for the text or strong tag
    for p in soup.find_all("p"):
        if "Aprenda" in p.text and "técnicas" in p.text:
            hero_p = p
            break
if hero_p:
    hero_p.clear()
    hero_p.append("Mais de ")
    strong = soup.new_tag("strong", attrs={"class": "text-gold"})
    strong.string = "50 Receitas Exclusivas"
    hero_p.append(strong)
    hero_p.append(" para transformar qualquer churrasco em um verdadeiro sucesso. Prepare carnes incrivelmente suculentas, macias e saborosas usando técnicas simples. Mesmo que você nunca tenha feito um churrasco antes.")

# Badges text
badges = soup.find_all("span", class_="text-primary-foreground/85")
if len(badges) >= 4:
    badges[0].string = "+50 receitas"
    badges[1].string = "Livro Digital (PDF)"
    badges[2].string = "Acesso imediato"
    badges[3].string = "Iniciante ao Avançado"

# Pricing
prices = soup.find_all(string=re.compile("R\$ 197"))
for p in prices:
    p.replace_with("R$ 197,00")
    
prices_today = soup.find_all(string=re.compile("R\$ 27"))
for p in prices_today:
    p.replace_with("R$ 17,90")
    
discounts = soup.find_all(string=re.compile("-86% hoje"))
for d in discounts:
    d.replace_with("-90% hoje")

# Call to Action Buttons
ctas = soup.find_all(string=re.compile("QUERO ENTRAR PARA A ELITE"))
for cta in ctas:
    cta.replace_with("QUERO RECEBER MEU LIVRO DE RECEITAS AGORA ")
ctas2 = soup.find_all(string=re.compile("QUERO ACESSO PREMIUM AGORA"))
for cta in ctas2:
    cta.replace_with("QUERO RECEBER MEU LIVRO DE RECEITAS AGORA ")
ctas3 = soup.find_all(string=re.compile("COMEÇAR MINHA EVOLUÇÃO"))
for cta in ctas3:
    cta.replace_with("QUERO RECEBER MEU LIVRO DE RECEITAS AGORA ")

# Quote
quote_h2 = soup.find("h2", string=re.compile("A verdadeira"))
if not quote_h2:
    for h2 in soup.find_all("h2"):
        if "A verdadeira" in h2.text:
            quote_h2 = h2
            break
if quote_h2:
    quote_h2.clear()
    quote_h2.append('"O segredo de um ')
    span = soup.new_tag("span", attrs={"class": "text-gold-gradient"})
    span.string = "grande churrasco"
    quote_h2.append(span)
    quote_h2.append(' não está na churrasqueira mais cara, mas nas receitas certas, nos temperos ideais e na técnica correta."')

# Guarantee subtitle
guarantee = soup.find("p", class_="text-muted-foreground")
if guarantee:
    guarantee.clear()
    guarantee.append("Você pode testar todo o conteúdo durante 7 dias. Se não ficar satisfeito, devolvemos ")
    strong = soup.new_tag("strong", attrs={"class": "text-foreground"})
    strong.string = "100% do seu dinheiro"
    guarantee.append(strong)
    guarantee.append(" — sem perguntas, sem burocracia.")

# Find main content list (what you'll learn)
# Look for a UL tag and replace its contents
lists = soup.find_all("ul")
if len(lists) >= 1:
    ul = lists[0]
    import copy
    if ul.find("li"):
        li_template = copy.copy(ul.find("li"))
        ul.clear()
        
        items = [
            "✅ Livro Digital (PDF)",
            "✅ Mais de 50 receitas de churrasco",
            "✅ Técnicas para deixar qualquer carne macia e suculenta",
            "✅ Temperos exclusivos e Marinadas profissionais",
            "✅ Ponto ideal de cada carne",
            "✅ Receitas de molhos e acompanhamentos",
            "✅ Dicas para churrasqueira a carvão, elétrica e parrilla",
            "🎁 Guia Completo de Temperos",
            "🎁 Manual dos Pontos da Carne",
            "🎁 Guia dos Cortes Bovinos"
        ]
        
        for item in items:
            new_li = copy.copy(li_template)
            span = new_li.find("span")
            if span:
                span.string = item
            else:
                new_li.string = item
            ul.append(new_li)

# Let's save the resulting HTML
with open("index.html", "w", encoding="utf-8") as f:
    f.write(str(soup))
