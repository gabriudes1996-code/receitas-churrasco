import re
from bs4 import BeautifulSoup

with open("original_site_fixed.html", "r") as f:
    html = f.read()

soup = BeautifulSoup(html, "html.parser")

# --- Title ---
if soup.title:
    soup.title.string = "O Maior Livro Digital de Receitas para Churrasco"

# --- Top Banner Timer Text ---
banner_p = soup.find(lambda t: t.name == "p" and "encerrará" in t.text.lower() or "encerra em" in t.text.lower())
if banner_p:
    for text_node in banner_p.find_all(string=True, recursive=False):
        if text_node.strip():
            text_node.replace_with("OFERTA ESPECIAL DE DIA DOS PAIS encerra em ")

# --- Main Headline ---
h1 = soup.find("h1")
if h1:
    h1.clear()
    h1.append("O MAIOR LIVRO DIGITAL DE ")
    span = soup.new_tag("span")
    span['class'] = "text-gold-gradient"
    span.string = "RECEITAS PARA CHURRASCO"
    h1.append(span)

# --- Subheadline ---
hero_p = h1.find_next("p")
if hero_p:
    hero_p.clear()
    hero_p.append("Mais de ")
    strong = soup.new_tag("strong")
    strong['class'] = "text-gold"
    strong.string = "50 Receitas Exclusivas"
    hero_p.append(strong)
    hero_p.append(" para transformar qualquer churrasco em um momento inesquecível. Aprenda receitas fáceis, técnicas de preparo, temperos irresistíveis e dicas que deixam qualquer carne muito mais saborosa. Mesmo que você nunca tenha feito um churrasco antes.")


# --- Info Badges ---
badges = soup.find_all(lambda tag: tag.name == "div" and tag.get('class') and 'inline-flex' in tag.get('class') and tag.find('span') and tag.find('svg'))
if len(badges) >= 4:
    badges[0].find('span').string = "+50 receitas exclusivas"
    badges[1].find('span').string = "Livro Digital em PDF"
    badges[2].find('span').string = "Acesso imediato"
    badges[3].find('span').string = "Iniciante ao Avançado"

badge_collection = soup.find(lambda tag: tag.name == "span" and "Coleção Premium" in tag.text)
if badge_collection:
    badge_collection.string = "O QUE VOCÊ RECEBE"

method_badge = soup.find(lambda tag: tag.name == "span" and "Método Premium" in tag.text)
if method_badge:
    method_badge.string = "PDF Digital"

# --- Prices ---
old_prices = soup.find_all(string=re.compile(r"R\$ ?(?:197|49),?(?:00|90)?"))
for p in old_prices:
    p.replace_with(p.replace("197,00", "49,90").replace("197", "49,90"))

prices = soup.find_all(string=re.compile(r"R\$ ?(?:27|12),?(?:00|90|97)?"))
for p in prices:
    p.replace_with(p.replace("27,00", "12,97").replace("27", "12,97").replace("17,90", "12,97"))

# Discounts
discounts = soup.find_all(string=re.compile(r"-\d+%"))
for d in discounts:
    d.replace_with("-74% hoje") # 49,90 to 12,97 is ~74% off

# --- Buttons CTA ---
buttons = soup.find_all("a", href=True)
for btn in buttons:
    span = btn.find("span", class_="relative")
    if span:
        # Keep the SVG and change text
        svg = span.find("svg")
        span.clear()
        span.append("QUERO RECEBER MEU LIVRO DE RECEITAS AGORA ")
        if svg:
            span.append(svg)

# --- Students Count ---
students = soup.find(string=re.compile(r"\+3\.000 alunos"))
if students:
    students.replace_with("+5.000 clientes satisfeitos")

# --- Sections ---

# "Para quem é o método?" -> "PARA QUEM É ESTE LIVRO?"
for h2 in soup.find_all("h2"):
    if "Para quem" in h2.text:
        h2.clear()
        h2.append("PARA QUEM É ESTE ")
        span = soup.new_tag("span")
        span['class'] = "text-gold-gradient"
        span.string = "LIVRO?"
        h2.append(span)
        # Fix list items
        ul = h2.find_next("ul")
        if ul:
            items = ["Quem ama churrasco", "Quem está começando", "Quem quer aprender novas receitas", "Quem deseja surpreender a família", "Quem procura um presente útil para o Dia dos Pais"]
            lis = ul.find_all("li")
            for i, li in enumerate(lis):
                if i < len(items):
                    p = li.find(lambda tag: tag.name in ["p", "span", "div"] and tag.text.strip())
                    if p:
                        if p.find("strong"):
                            p.find("strong").string = items[i]
                            # clear rest
                            for child in p.contents:
                                if child.name != "strong":
                                    if type(child) == type(p.string): # NavigableString
                                        child.replace_with("")
                        else:
                            p.string = items[i]

    if "O que você vai aprender" in h2.text:
        ul = h2.find_next("ul")
        if ul:
            items = ["Como escolher a carne ideal", "Como temperar corretamente", "Como controlar o fogo", "Como acertar o ponto", "Como deixar a carne mais macia", "Como servir um churrasco completo"]
            lis = ul.find_all("li")
            for i, li in enumerate(lis):
                if i < len(items):
                    txt = li.find(string=lambda t: t and len(t.strip()) > 5)
                    if txt: txt.replace_with(items[i])

# --- "O que está incluso" section (Bonus) ---
bonus_list = soup.find(lambda t: t.name == "ul" and "✅" in t.text and "🎁" in t.text)
if bonus_list:
    h_b = bonus_list.find_previous("p", string=re.compile("Bônus exclusivos"))
    if h_b: h_b.string = "🎁 BÔNUS EXCLUSIVOS"
    
    items = [
        "✅ Mais de 50 receitas de churrasco",
        "✅ Técnicas para carnes suculentas",
        "🎁 Guia Completo de Temperos",
        "🎁 Manual dos Pontos da Carne",
        "🎁 Guia dos Cortes Bovinos",
        "🎁 Receitas de Molhos e Acompanhamentos"
    ]
    lis = bonus_list.find_all("li")
    for i, li in enumerate(lis):
        if i < len(items):
            span_text = li.find("span")
            if span_text: span_text.string = items[i]

# --- Quotes ---
quotes = soup.find_all("h2", string=re.compile(r"O segredo"))
for q in quotes:
    q.clear()
    q.append('"O melhor churrasco não depende da churrasqueira mais cara. Depende das ')
    span = soup.new_tag("span")
    span['class'] = "text-gold-gradient"
    span.string = "receitas certas"
    q.append(span)
    q.append(', dos temperos certos e da vontade de reunir quem você ama."')

# --- Guarantee ---
guarantee = soup.find("h2", string=re.compile("7 dias para testar"))
if guarantee: guarantee.string = "GARANTIA DE 7 DIAS"
guarantee_p = soup.find("p", string=re.compile("Teste por 7 dias.*"))
if guarantee_p:
    guarantee_p.clear()
    guarantee_p.append("Você pode acessar todo o conteúdo durante 7 dias. Se não gostar, basta solicitar o reembolso dentro do prazo e ")
    st = soup.new_tag("strong", attrs={'class': 'text-foreground'})
    st.string = "devolveremos 100% do valor pago"
    guarantee_p.append(st)
    guarantee_p.append(".")

# --- FAQ ---
faq_section = soup.find("h2", string=re.compile("Perguntas.*frequentes", re.IGNORECASE))
if faq_section:
    buttons_faq = document.find_all("button", attrs={"aria-controls": True}) if 'document' in locals() else soup.find_all("button", attrs={"aria-controls": True})
    q_a = [
        ("É um livro físico?", "Não. É um PDF digital enviado imediatamente após a compra."),
        ("Funciona para iniciantes?", "Sim. Todas as receitas possuem explicações simples e passo a passo."),
        ("Posso acessar pelo celular?", "Sim. Você pode ler no celular, tablet ou computador."),
        ("Em quanto tempo recebo?", "Logo após a confirmação do pagamento pelo sistema."),
        ("Tem garantia?", "Sim, você tem 7 dias de garantia incondicional.")
    ]
    for i, btn in enumerate(buttons_faq):
        if i < len(q_a):
            # The button text is mixed with svg, find the text node and replace it
            for child in btn.contents:
                if type(child) == type(btn.string):
                    child.replace_with(q_a[i][0])
            # The answer div
            ans_id = btn.get("aria-controls")
            ans_div = soup.find("div", id=ans_id)
            if ans_div:
                ans_div.string = q_a[i][1]
                ans_div['class'] = ans_div.get('class', []) + ['text-muted-foreground', 'pt-0', 'pb-4']


# --- Footer ---
footer = soup.find("footer")
if footer:
    ps = footer.find_all("p")
    if len(ps) >= 1:
        ps[0].string = "© 2026 Receitas Premium de Churrasco. Todos os direitos reservados."
    if len(ps) >= 2:
        ps[1].string = "Este produto é um livro digital (PDF) com receitas e dicas para preparo de churrasco."

# Final conversion to text
final_html = str(soup)

# Remove React CSR scripts
final_html = re.sub(r"<link href=\"https://carnesartesanaischefalexandre\.vercel\.app/assets/[^\"]+\.js\" rel=\"modulepreload\"/>", "", final_html)
final_html = re.sub(r"<script class=\"\$tsr\".*?</script>", "", final_html, flags=re.DOTALL)
final_html = re.sub(r"<script async=\"\" type=\"module\">import\(\"https://carnesartesanaischefalexandre\.vercel\.app[^\"]+\"\)</script>", "", final_html)

# Add timer JS
timer_script = """
<script>
document.addEventListener("DOMContentLoaded", function() {
    var timerElement = document.querySelector(".bg-destructive span.font-mono");
    if(timerElement) {
        var time = 14 * 60 + 43; // 14:43 as requested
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

with open("index.html", "w") as f:
    f.write(final_html)

print("Text updated successfully!")
