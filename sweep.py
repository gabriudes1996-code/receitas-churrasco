import re
from bs4 import BeautifulSoup

with open("original_site_fixed.html", "r", encoding="utf-8") as f:
    html = f.read()

soup = BeautifulSoup(html, "html.parser")

# Meta Tags
for meta in soup.find_all("meta"):
    if meta.get("property") == "og:title" or meta.get("name") == "twitter:title":
        meta["content"] = "O Maior Livro Digital de Receitas para Churrasco"
    if meta.get("property") == "og:description" or meta.get("name") == "twitter:description" or meta.get("name") == "description":
        meta["content"] = "Aprenda receitas fáceis, técnicas de preparo, temperos irresistíveis e dicas que deixam qualquer carne muito mais saborosa."
if soup.title:
    soup.title.string = "O Maior Livro Digital de Receitas para Churrasco"

# General text replacements in entire tree using NavigableString
from bs4 import NavigableString

text_replacements = {
    "Tradição Europeia": "Especial Churrasco",
    "Método Premium": "O que você recebe",
    "Mestre charcuteiro apresentando tábua artesanal premium": "Livro de Receitas para Churrasco",
    "Método Carnes Artesanais": "Receitas Premium de Churrasco",
    "salames, bacon e carnes curadas artesanais": "carnes para churrasco",
    "pacote de bacon gourmet": "uma picanha",
    "círculo dos que produzem carnes premium em casa": "círculo dos mestres churrasqueiros",
    "com método, técnica e orgulho artesanal.": "com método, técnica e muito sabor.",
    "O segredo de uma": "O segredo de um",
    "grande charcutaria": "grande churrasco",
    "está na cura": "está no tempero",
    "na paciência": "na técnica",
    "Você vai dominar a arte da charcutaria": "Você vai dominar a arte do churrasco",
    "produzir as próprias carnes": "preparar o próprio churrasco",
}

for node in soup.find_all(string=True):
    if type(node) == NavigableString:
        original = node.string
        replaced = original
        for old, new in text_replacements.items():
            replaced = replaced.replace(old, new)
        if replaced != original:
            node.replace_with(replaced)

# 1. Top Banner
banner = soup.find(lambda t: t.name == "p" and "encerra" in t.text.lower())
if banner:
    for c in banner.contents:
        if type(c) == NavigableString and c.strip():
            c.replace_with("OFERTA ESPECIAL DE DIA DOS PAIS encerra em ")

# 2. Main Hero Section
h1 = soup.find("h1")
if h1:
    h1.clear()
    h1.append("O MAIOR LIVRO DIGITAL DE ")
    span = soup.new_tag("span", attrs={"class": "text-gold-gradient"})
    span.string = "RECEITAS PARA CHURRASCO"
    h1.append(span)

hero_p = h1.find_next("p")
if hero_p:
    hero_p.clear()
    hero_p.append("Mais de ")
    st = soup.new_tag("strong", attrs={"class": "text-gold"})
    st.string = "50 Receitas Exclusivas"
    hero_p.append(st)
    hero_p.append(" para transformar qualquer churrasco em um momento inesquecível. Aprenda receitas fáceis, técnicas de preparo, temperos irresistíveis e dicas que deixam qualquer carne muito mais saborosa. Mesmo que você nunca tenha feito um churrasco antes.")

# Badges below Hero
badges = soup.find_all("div", class_=re.compile("inline-flex.*bg-black/40"))
badge_texts = [
    "✅ Livro Digital em PDF",
    "✅ Mais de 50 receitas",
    "✅ Acesso imediato",
    "✅ Técnicas e Temperos"
]
b_idx = 0
for b in badges:
    span = b.find("span")
    if span and b_idx < len(badge_texts):
        span.string = badge_texts[b_idx]
        b_idx += 1

# Features list under hero button
features_ul = soup.find("ul", class_="space-y-2.5 mb-6")
if features_ul:
    features_ul.clear()
    f_items = [
        "✅ Receitas de carnes bovinas, suínas e frango",
        "✅ Temperos e marinadas",
        "✅ Molhos especiais e Farofas",
        "✅ Técnicas para carnes mais macias e suculentas",
        "✅ Dicas para churrasqueira a carvão e elétrica"
    ]
    for fi in f_items:
        li = soup.new_tag("li", attrs={"class": "flex items-start gap-2 text-[13px] font-medium text-primary-foreground/95"})
        s = soup.new_tag("span")
        s.string = fi
        li.append(s)
        features_ul.append(li)

# 3. Middle Sections (H2s and Lists)
all_sections = soup.find_all("section")
for sec in all_sections:
    h2 = sec.find("h2")
    if not h2: continue
    h2_text = h2.text.lower()
    
    # 3.1 "Para quem é..."
    if "para quem é" in h2_text:
        # Change to VOCÊ PROVAVELMENTE JÁ PASSOU POR ISSO
        h2.clear()
        h2.append("VOCÊ PROVAVELMENTE JÁ ")
        span = soup.new_tag("span", attrs={"class": "text-gold-gradient"})
        span.string = "PASSOU POR ISSO"
        h2.append(span)
        
        ul = sec.find("ul")
        if ul:
            ul.clear()
            items = [
                "🥩 Carne que ficou seca.",
                "🔥 Carne que queimou por fora e ficou crua por dentro.",
                "🧂 Tempero sem sabor.",
                "😔 Não saber qual o ponto ideal da carne.",
                "💸 Gastar caro em churrasco e não obter um bom resultado."
            ]
            for it in items:
                li = soup.new_tag("li", attrs={"class": "flex items-start gap-3 bg-black/20 p-4 rounded-xl border border-white/5"})
                div = soup.new_tag("div")
                p = soup.new_tag("p", attrs={"class": "text-primary-foreground/80 leading-relaxed"})
                p.string = it
                div.append(p)
                li.append(div)
                ul.append(li)

    # 3.2 "O que está incluso" -> MAIS DE 50 RECEITAS INCLUÍDAS
    elif "o que está incluso" in h2_text or "módulos" in h2_text:
        h2.clear()
        h2.append("MAIS DE 50 ")
        span = soup.new_tag("span", attrs={"class": "text-gold-gradient"})
        span.string = "RECEITAS INCLUÍDAS"
        h2.append(span)
        
        p_desc = h2.find_next("p")
        if p_desc:
            p_desc.string = "Picanha Tradicional • Picanha na Manteiga • Fraldinha • Costela Bovina • Cupim • Maminha • Alcatra • Contra Filé • Prime Rib • Tomahawk • T-Bone • Short Rib • Panceta • Costelinha Suína • Linguiça Especial • Asa de Frango • Coração • Coxinha da Asa • Queijo Coalho • Pão de Alho • Milho na Brasa • Batata Assada • Farofa Especial • Vinagrete • Molho Barbecue • Molho de Alho • Chimichurri... e muito mais."
            
        # Clean existing cards or blocks inside this section
        grid = sec.find("div", class_=re.compile("grid"))
        if grid:
            grid.clear()
            # Just put a neat list
            cards = [
                ("👨‍👩‍👧 IDEAL PARA O DIA DOS PAIS", "Surpreenda seu pai, sua família e seus amigos preparando um churrasco com sabor de churrascaria. Receitas simples e fáceis de reproduzir."),
                ("✅ O QUE VOCÊ VAI APRENDER", "Como escolher a carne ideal. Como temperar. Como controlar o fogo. Como acertar o ponto. Como servir completo."),
                ("🎁 BÔNUS EXCLUSIVOS", "Guia Completo de Temperos. Manual dos Pontos da Carne. Guia dos Cortes Bovinos. Receitas de Molhos e Acompanhamentos.")
            ]
            for title, desc in cards:
                c = soup.new_tag("div", attrs={"class": "bg-card border border-border rounded-2xl p-6"})
                h3 = soup.new_tag("h3", attrs={"class": "font-heading text-xl font-bold text-foreground mb-3 flex items-center gap-2"})
                h3.string = title
                p = soup.new_tag("p", attrs={"class": "text-muted-foreground text-sm leading-relaxed mb-4"})
                p.string = desc
                c.append(h3)
                c.append(p)
                grid.append(c)


# Buttons and Pricing
for node in soup.find_all(string=True):
    if type(node) == NavigableString:
        original = node.string
        replaced = original
        replaced = replaced.replace("R$ 197", "50").replace("R$ 197,00", "R$ 49,90")
        replaced = replaced.replace("197,00", "49,90")
        replaced = replaced.replace("R$ 27,00", "R$ 12,97")
        replaced = replaced.replace("27,00", "12,97")
        if replaced != original:
            node.replace_with(replaced)

discounts = soup.find_all(string=re.compile(r"-\d+%"))
for d in discounts: d.replace_with("-74% OFF")

btns = soup.find_all("a", href=True)
for btn in btns:
    span = btn.find("span", class_="relative")
    if span:
        for c in span.contents:
            if type(c) == NavigableString:
                c.replace_with("QUERO RECEBER MEU LIVRO DE RECEITAS AGORA ")

# FAQs
faq_q = [
    "É um livro físico?",
    "Funciona para iniciantes?",
    "Posso acessar pelo celular?",
    "Em quanto tempo recebo?",
    "A compra é segura?"
]
faq_a = [
    "Não. É um PDF digital enviado imediatamente após a compra.",
    "Sim. Todas as receitas possuem explicações simples e passo a passo.",
    "Sim. Leia no celular, computador ou tablet.",
    "Logo após a confirmação do pagamento.",
    "Sim. Ambiente seguro, pagamento protegido e garantia de 7 dias."
]
faq_sec = soup.find("h2", string=re.compile("Perguntas.*frequentes", re.IGNORECASE))
if faq_sec:
    buttons_faq = soup.find_all("button", attrs={"aria-controls": True})
    for i, btn in enumerate(buttons_faq):
        if i < len(faq_q):
            for child in btn.contents:
                if type(child) == NavigableString:
                    child.replace_with(faq_q[i])
            ans_id = btn.get("aria-controls")
            ans_div = soup.find("div", id=ans_id)
            if ans_div:
                ans_div.string = faq_a[i]

# Quotes (the review section near the footer)
qs = soup.find_all("h2", string=re.compile("O segredo de um"))
for q in qs:
    q.clear()
    q.append('"O melhor churrasco não depende da churrasqueira mais cara. Depende das ')
    s = soup.new_tag("span", attrs={"class": "text-gold-gradient"})
    s.string = "receitas certas"
    q.append(s)
    q.append(', dos temperos certos e da vontade de reunir quem você ama."')

# Guarantee
g_h2 = soup.find("h2", string=re.compile("7 dias para testar"))
if g_h2: g_h2.string = "GARANTIA DE 7 DIAS"
g_p = soup.find("p", string=re.compile("Teste por 7 dias.*"))
if g_p:
    g_p.clear()
    g_p.append("Você pode acessar todo o conteúdo durante 7 dias. Se não gostar, basta solicitar o reembolso dentro do prazo e ")
    st = soup.new_tag("strong", attrs={"class": "text-foreground"})
    st.string = "devolveremos 100% do valor pago"
    g_p.append(st)
    g_p.append(".")

# Footer
footer = soup.find("footer")
if footer:
    ps = footer.find_all("p")
    if len(ps) >= 1:
        ps[0].string = "© 2026 Receitas Premium de Churrasco. Todos os direitos reservados."
    if len(ps) >= 2:
        ps[1].string = "Este produto é um livro digital (PDF) com receitas e dicas para preparo de churrasco."

final_html = str(soup)

# Remove React CSR scripts
final_html = re.sub(r"<link href=\"https://carnesartesanaischefalexandre\.vercel\.app/assets/[^\"]+\.js\" rel=\"modulepreload\"/>", "", final_html)
final_html = re.sub(r"<script class=\"\$tsr\".*?</script>", "", final_html, flags=re.DOTALL)
final_html = re.sub(r"<script async=\"\" type=\"module\">import\(\"https://carnesartesanaischefalexandre\.vercel\.app[^\"]+\"\)</script>", "", final_html)

# Timer
timer_script = """
<script>
document.addEventListener("DOMContentLoaded", function() {
    var timerElement = document.querySelector(".bg-destructive span.font-mono");
    if(timerElement) {
        var time = 14 * 60 + 43; 
        var interval = setInterval(function() {
            var m = Math.floor(time / 60);
            var s = time % 60;
            timerElement.textContent = "00:" + (m < 10 ? "0" + m : m) + ":" + (s < 10 ? "0" + s : s);
            time--;
            if(time < 0) clearInterval(interval);
        }, 1000);
    }
});
</script>
</body>
"""
final_html = final_html.replace("</body>", timer_script)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(final_html)

print("Swept all text successfully")
