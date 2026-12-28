#!/usr/bin/env python3
"""Render the portable Pharmac catalogue. The source of commercial product data is dist/data/products.json."""
from pathlib import Path
from html import escape as e
from urllib.parse import quote
import json, re
R=Path(__file__).resolve().parents[1]
D=R/'dist'
T=R/'templates'
def read(p):return p.read_text(encoding='utf-8')
def load(p):return json.loads(read(p))
def write(p,s):p.write_text(s,encoding='utf-8')
products=load(D/'data/products.json')
by_id={p['id']:p for p in products}
departments=load(T/'department-order.json')
maps=load(T/'office-maps.json')
icons=read(T/'icons.svg')
icons=icons.replace('</defs>', '''<symbol id="i-mission" viewBox="0 0 32 32"><path d="M26 13a12 12 0 1 1-7-7M21.7 13A7 7 0 1 1 18 10"/><circle cx="15" cy="17" r="2"/><path d="M15 17 24 8V5l4-3v4h3l-4 4h-4"/></symbol>
<symbol id="i-vision" viewBox="0 0 32 32"><path d="M2 16Q16-3 30 16Q16 35 2 16Z"/><circle cx="16" cy="16" r="5"/><path d="M16 2v2M6 5l1 2M26 5l-1 2"/></symbol>
<symbol id="i-values" viewBox="0 0 32 32"><path d="m16 3 11 4v9c0 7-8 12-11 13-3-1-11-6-11-13V7z"/><path d="m10 15 4 4 8-8"/></symbol>
<symbol id="i-fb" viewBox="0 0 24 24"><path fill="currentColor" stroke="none" d="M22.8 12a10.8 10.8 0 1 0-12.5 10.65v-7.5H7.55v-3.13h2.75v-2.4c0-2.75 1.64-4.27 4.15-4.27 1.2 0 2.46.22 2.46.22v2.68h-1.38c-1.36 0-1.8.85-1.8 1.73v2.04h3.04l-.48 3.14h-2.56v7.5A10.8 10.8 0 0 0 22.8 12Z"/></symbol>
<symbol id="i-wa" viewBox="0 0 24 24"><path d="M3 21l1.4-5a9.4 9.4 0 1 1 4 4Z"/><path stroke="none" fill="currentColor" d="M8 6.9c.4-.3 1.6-.25 1.8.2l1 2.4c.18.45-.65 1.26-1 1.7.5 1.26 1.9 2.57 3.5 3.2l1.3-1.48 2.91 1.4c.4 1.7-1.16 3.2-3.2 2.8C8.4 15.8 4.83 9.43 8 6.9Z"/></symbol>
<symbol id="i-time" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></symbol></defs>''')
def icon(k):return f'<svg class="ico" aria-hidden="true"><use href="#i-{k}"/></svg>'
fb='https://www.facebook.com/people/Pharmac-Drugs-Pvt-Ltd-/100064847251815/'
wa='https://wa.me/919356394565'
mail='info@pharmacdrugs.com'
email=f'<a href="mailto:{mail}">{icon("mail")}{mail}</a>'
def tel(n='9356394565'):return f'<a href="tel:+91{n}">{icon("phone")}+91 {n[:5]} {n[5:]}</a>'
social=f'<div class="social"><a href="{fb}" target="_blank" rel="noopener" aria-label="Facebook">{icon("fb")}</a><a href="{wa}" target="_blank" rel="noopener" aria-label="WhatsApp">{icon("wa")}</a></div>'
names={'index':'Home','about':'About Us','orthopaedics':'Orthopaedics','gynaecology':'Gynaecology','paediatrics':'Pediatricians','general-medicine':'Physician','contact':'Contact'}
office='304, Turning Point, Near Kamrej Police Station, Surat – 394180'
second='Sr. No. 21/2, Deshpande Estate, Harikripa Nagar, Baramati – 413102, Dist. Pune'
def logo(base):
 return f'<a class="logo" href="{base}index.html"><img src="{base}assets/images/logo-corporate.webp" width="656" height="167" alt="Pharmac Drugs Pvt. Ltd. – Home"></a>'
def header(base,active):
 nav=''.join('<a '+('aria-current="page" ' if active==k else '')+f'href="{base}{k}.html">{v}</a>' for k,v in names.items())
 return f'''<div class="info"><div class="wrap"><a class="address" href="{base}contact.html#surat">{icon("location")}{office}</a>{tel()}{email}{social}</div></div>
<header><div class="wrap bar">{logo(base)}
<nav id="nav" aria-label="Main">{nav}<a class="mobileall" href="{base}products.html">All Products</a></nav>
<div class="tools"><a class="searchbtn" href="{base}products.html#search" aria-label="Search all products">{icon("search")}</a>
<button id="hamburger" type="button" aria-label="Open menu" aria-controls="nav" aria-expanded="false"><span></span><span></span><span></span></button></div>
</div></header>'''
def footer(base):
 links=''.join(f'<a href="{base}{k}.html">{names[k]}</a>' for k in [*departments,'index','about','contact'])
 return f'''<footer><div class="wrap foot"><div>{logo(base)}<h2>About Us</h2><p>Welcome to Pharmac Drugs Pvt Ltd, a growing pharma company with a proven track record of delivering high-quality products and services to our customers.</p><p>Since our founding in 2015, we have been committed to continuous improvement and have established a robust quality management system based on ISO 9001:2015 standards.</p>{social}</div>
<div class="footlinks"><h2>Quick Links</h2>{links}<a href="{base}products.html">All Products</a><a href="{base}catalogue.html">Product Catalogue</a></div>
<div class="touch"><h2>Get In Touch</h2><a href="{base}contact.html#surat">{icon("location")}<span>Pharmac Drugs Pvt Ltd<br>{office}</span></a>{tel()}{email}<a href="{base}contact.html#baramati">Registered Office in Baramati</a></div></div>
<div class="wrap legal"><span>© <span data-year>2026</span> Pharmac Drugs Pvt. Ltd. All rights reserved.</span><a href="{base}privacy.html">Privacy</a><span>Designed &amp; Developed by Next Media Brands</span></div></footer>'''
created=[]
def page(path,title,body,active='',desc=''):
 base='../' if '/' in path else ('/' if path=='404.html' else '')
 desc=desc or 'Pharmac Drugs Pvt. Ltd. | Our company, product portfolio and offices in Surat and Baramati.'
 doc=f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)} | Pharmac Drugs Pvt. Ltd.</title><meta name="description" content="{e(desc)}"><meta name="theme-color" content="#112d52">
<meta property="og:title" content="{e(title)} | Pharmac Drugs Pvt. Ltd."><meta property="og:image" content="{base}assets/images/brand-social.webp">
<link rel="icon" href="{base}assets/images/favicon-corporate.png"><link rel="stylesheet" href="{base}assets/css/fonts.css"><link rel="stylesheet" href="{base}assets/css/style.css">
<script defer src="{base}assets/js/site.js"></script></head>
<body><a href="#main" class="skip">Skip to main content</a>{icons}{header(base,active)}
<main id="main">{body}</main>{footer(base)}</body></html>'''
 write(D/path,doc)
 created.append(path)
def banner(title,num=2,base='',sub=False):
 mid=f'<span>/</span><a href="{base}products.html">Products</a>' if sub else ''
 return f'''<section class="banner"><img src="{base}assets/theme/banner{num}.jpg" alt=""><div class="wrap"><h1>{e(title)}</h1><div class="crumb"><a href="{base}index.html">Home</a>{mid}<span>/</span>{e(title)}</div></div></section>'''
def eyebrow(t):return f'<div class="kicker">{t}</div>'
def cta(text,url,kind='',ic=''):return f'<a class="btn {kind}" href="{url}">{icon(ic) if ic else ""}{text}</a>'
def hero():
 podium=''.join(f'<span class="tier t{i}"><img src="assets/theme/{n}.png" width="580" height="376" alt="{alt}"></span>' for i,(n,alt) in enumerate([('05','Acconex-SP'),('02','Sure-Flex'),('18','Oxxovit Pro')]))
 slides=[
 ('care','For a healthier life','A Legacy of <br>Excellence in <br><em>Health Care</em>',cta('Explore Products','products.html')+cta('About Us','about.html','outline'),'<img src="assets/theme/care.webp" alt="A paediatrician examining a smiling child" fetchpriority="high">'),
 ('research','Our commitment','Quality. Care. <br><em>Wellness.</em>',cta('Our Mission','index.html#mission')+cta('About Us','about.html','outline'),'<img src="assets/theme/research.webp" alt="A scientist working with a microscope" fetchpriority="low">'),
 ('range','Pharmac Drugs Pvt. Ltd.','Our Product <br><em>Portfolio</em>',cta('Explore Products','products.html')+cta('Contact Us','contact.html','outline'),f'<div class="studio"><div class="stage">{podium}</div></div>')]
 frames='';dots=''
 for i,(key,label,title,actions,media) in enumerate(slides):
  tag='h1' if not i else 'h2'
  frames+=f'''<div class="slide {key} {'active' if not i else ''}" aria-hidden="{'true' if i else 'false'}" role="group" aria-label="{i+1} of 3" {'inert' if i else ''}><div class="scene">{media}</div><div class="wrap caption"><div><div class="intro"><svg width="47" height="23" viewBox="0 0 48 23" aria-hidden="true"><path d="M1 12h12l4-6 5 14 5-18 5 13 3-3h11" stroke="currentColor" fill="none" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>{label}</div><{tag}>{title}</{tag}><div class="actions">{actions}</div></div></div></div>'''
  dots+=f'<button aria-label="Show slide {i+1} – {label}" aria-pressed="{str(i==0).lower()}" data-slide="{i}"></button>'
 return f'''<section class="hero" aria-label="Pharmac highlights" aria-roledescription="carousel">{frames}<div class="wrap slidebar"><div class="slidebuttons">{dots}<button class="play" aria-label="Pause slideshow"><span></span></button></div></div></section>'''
areas=[
 ('gynaecology','Gynaecology','Gynaecology is the medical specialty that deals with the health of the female reproductive system.'),
 ('general-medicine','Physicians','Physicians are medical professionals who diagnose and treat illnesses to help people maintain good health.'),
 ('paediatrics','Pediatricians','Pediatricians are doctors who specialize in the medical care of infants, children, and adolescents.'),
 ('orthopaedics','Orthopaedics','Orthopedic medicine deals with the diagnosis and treatment of conditions affecting bones, joints, muscles, and the skeletal system.')]
def portfolio():
 area_cards=''.join(f'''<a class="area" href="{k}.html"><img src="assets/theme/area{i}.png" width="375" height="245" alt="" loading="lazy"><div><h3>{n}</h3><p>{desc}</p><span>{'Contact Us' if k=='paediatrics' else 'Explore Products'}</span></div></a>''' for i,(k,n,desc) in enumerate(areas,1))
 return f'''<section class="portfolio section"><div class="wrap"><div class="foliohead"><h2>Product Portfolio</h2><p>Pharmac Drugs offers tablets and medicines for gynaecology, physicians, orthopaedics and pediatrics.</p>{cta('Explore Products','products.html')}</div><div class="areas">{area_cards}</div></div></section>'''
mission='To improve the health and well-being of people by providing affordable, safe, and effective pharmaceutical products that meet the highest quality standards.'
vision='To be a leading provider of cost-effective pharmaceutical products that enhance the quality of life for people around the world while maintaining a commitment to social responsibility, ethical business practices, and sustainable growth.'
values='''<strong>Quality</strong> — We are committed to producing high-quality products that meet the most stringent regulatory standards.</p><p><strong>Affordability</strong> — We strive to make our products accessible to as many people as possible by keeping them affordable.</p><p><strong>Innovation</strong> — We continually look for ways to improve our products and services.'''
def pillars():
 return ''.join(f'<article id="{k}"><span class="ring">{icon(k)}</span><div><h2>{k.title()}</h2><p>{text}</p></div></article>' for k,text in [('mission',mission),('vision',vision),('values',values)])
intro=f'''<section class="section"><div class="wrap split"><div>{eyebrow('Welcome to Pharmac Drugs')}<h2>About Us</h2>
<p>Since 2015, we've pioneered economic, unique, and quality pharmaceutical products that redefine industry standards. Committed to innovation and excellence, we strive to improve global health outcomes through our unwavering dedication to research, development, and customer satisfaction.</p>
<p>With a strong foundation built on integrity and expertise, we continue to lead the way in delivering cutting-edge solutions that make a meaningful difference in people's lives.</p>
{cta('Read More','about.html','outline')}<div class="connect">Get Connected With Us {social}</div></div><div class="principles">{pillars()}</div></div></section>'''
page('index.html','A Legacy of Excellence in Health Care',hero()+intro+portfolio(),'index')
about='''<p>Welcome to Pharmac Drugs Pvt Ltd, a growing pharma company with a proven track record of delivering high-quality products and services to our customers. Since our founding in 2015, we have been committed to continuous improvement and have established a robust quality management system based on ISO 9001:2015 standards.</p>
<p>Our ISO 9001:2015 certification is a testament to our commitment to quality and customer satisfaction.</p>
<p>At Pharmac Drugs Pvt Ltd, we specialize in providing cost-effective marketing solutions to pharmaceutical companies, helping them to reach their target customers and achieve their business goals. Our team of experienced professionals is dedicated to providing personalized service and support to each of our clients, and we take pride in our ability to deliver results.</p>
<p>We believe in building long-term relationships with our customers and partners, and we are committed to maintaining the highest ethical standards in all of our business practices. We strive to exceed our customers’ expectations and are always looking for ways to improve our products and services.</p>
<p>Thank you for considering Pharmac Drugs Pvt Ltd for your pharma needs. Please contact us to learn more about our services and how we can help your business succeed.</p>'''
page('about.html','About Us',banner('About Us')+f'''<section class="wrap section split story"><div>{eyebrow('Since 2015')}<h2>Pharmac Drugs Pvt. Ltd.</h2>{about}{cta('Contact Us','contact.html')}</div><img class="storyphoto" src="assets/theme/about.webp" alt="Pharmaceutical laboratory team"></section>''','about')
def composition(p):
 if p['verify']:
  return {'zoxibiya-gel':'Etoricoxib, linseed oil and methyl salicylate. Contact us for the complete formulation.',
    'oxxocal-plus':'CCM, zinc, magnesium, manganese, copper, boron, calcitriol and K2-7.',
    'nuromac-od':'Folic acid, pyridoxine and vitamin D3. Contact us for the complete formulation.',
    'toxolax':'Contact us for the complete botanical formulation.',
    'oxetech-s':'Sucralfate and oxetacaine.'}[p['id']]
 return p['composition']
def brand(p,base=''):
 return f'<img loading="lazy" class="brand" alt="{e(p["name"])}" src="{base}{p["art"]}">'
def photo(p,base=''):
 if p['image']:
  return f'<div class="photo"><img src="{base}{p["image"]}" alt="{e(p["name"])} pack" loading="lazy" width="1448" height="1086"></div>'
 return f'<div class="photo artwork"><div>{brand(p,base)}</div></div>'
def table(p):
 rows=[('Brand Name',p['name']),('Packaging Size',p['pack']),('Description' if p['description'] or p['verify'] else 'Contains',composition(p)),('Form',p['form'])]
 return '<dl>'+''.join(f'<div><dt>{k}</dt><dd>{e(v)}</dd></div>' for k,v in rows if v)+'</dl>'
def card(p):
 search=e(' '.join((p['name'],composition(p),p['form'],p['pack'])))
 return f'''<article class="card" data-form="{e(p['form'])}" data-key="{search}"><a href="{p['detail_page']}" aria-label="View {e(p['name'])}">{photo(p)}</a>
 <div class="inside"><h2><a href="{p['detail_page']}">{e(p['name'])}</a></h2><p class="kind">{e(p['form'])}{' · '+e(p['pack']) if p['pack'] else ''}</p>
 <p class="formula">{e(composition(p))}</p><a class="text-link" href="{p['detail_page']}">Product Details</a></div></article>'''
def tools(group,active):
 choices=''.join(f'<option>{e(fo)}</option>' for fo in sorted({p['form'] for p in group}))
 links=''.join(f'<a href="{k}.html" '+('aria-current="page"' if active==k else '')+'>'+n+'</a>' for k,n in [('products','All Products')]+[(k,names[k]) for k in departments])
 return f'''<nav class="deptnav" aria-label="Departments">{links}</nav>
 <div class="filters" id="search"><label>{icon('search')}<input id="query" type="search" placeholder="Search by product or ingredient" aria-label="Search by product or ingredient"></label><select id="type" aria-label="Filter by form"><option value="">All forms</option>{choices}</select><div class="count" role="status">{len(group)} products</div></div>'''
def listing(group,active):
 return f'''<section class="wrap listing" data-list>{tools(group,active)}<div class="productgrid">{''.join(card(p) for p in group)}</div>
 <div class="empty" hidden><p>No matching products. Try a different name or form.</p><button class="btn clear">Clear filters</button></div>
 <div class="bottom">{cta('Printable Catalogue','catalogue.html','outline')}{cta('Contact Us','contact.html')}</div></section>'''
page('products.html','Product Portfolio',banner('Product Portfolio',2)+listing(products,'products'),'products')
for k,num in zip(departments,[1,4,3,2]):
 data=[by_id[id] for id in departments[k]]
 if data:content=listing(data,k)
 else:
  content=f'''<section class="wrap section child"><img src="assets/theme/area3.png" alt="A doctor meeting a family"><div>{eyebrow('Pediatricians')}<h2>Product Enquiries</h2><p>For information about our paediatric range, please contact our team.</p>
  <div class="contactlist">{tel()}{email}</div><div class="actions">{cta('Contact Us','contact.html?product=Paediatric%20products#enquiry')}{cta('WhatsApp',wa+'?text=Please%20share%20information%20about%20paediatric%20products.','outline','wa')}</div></div></section>'''
 page(k+'.html',names[k],banner(names[k],num)+content,k)
for stale in (D/'products').glob('*.html'):
 if stale.name not in [Path(p['detail_page']).name for p in products]:stale.unlink()
for p in products:
 name=p['name']
 request='Please share the current product information for '+name+'.'
 visual=photo(p,'../')
 if p['image']:visual=f'<button class="zoom" aria-label="Enlarge {e(name)} pack" type="button">{visual}<span>{icon("search")}</span></button><dialog><button type="button" aria-label="Close image">×</button><img src="../{p["image"]}" loading="lazy" alt="{e(name)} pack"></dialog>'
 extra=brand(p,'../') if p['image'] else ''
 info='<p class="note">Please contact Pharmac Drugs for the full composition and strengths on the current label.</p>' if p['verify'] else ''
 content=f'''<section class="section wrap detail"><div>{visual}</div><div>{extra}<h2>Product Details</h2>
 {table(p)}{info}<div class="actions">{cta('Enquire Now','../contact.html?product='+quote(name)+'#enquiry')}{cta('WhatsApp',wa+'?text='+quote(request),'outline','wa')}</div>
 <a class="text-link" href="../products.html">All Products</a></div></section>'''
 page(p['detail_page'],name,banner(name,2,'../',True)+content,'products',f'{name} | {p["form"]} | Pharmac Drugs product details and enquiries.')
def row(p):
 return f'''<tr data-form="{e(p['form'])}" data-key="{e(p['name']+' '+composition(p)+' '+p['form']+' '+p['pack'])}"><th scope="row"><a href="{p['detail_page']}">{e(p['name'])}</a></th><td>{e(p['form'])}</td><td>{e(p['pack'])}</td><td>{e(composition(p))}</td></tr>'''
page('catalogue.html','Product Catalogue',banner('Product Catalogue')+f'''<section class="wrap listing" data-list><div class="printlogo">{logo('')}<h2>Product Catalogue</h2></div>{tools(products,'catalogue')}<button type="button" class="btn" id="print">Print Catalogue</button><div class="tablewrap"><table><thead><tr><th>Product</th><th>Form</th><th>Pack</th><th>Composition or description</th></tr></thead><tbody>{''.join(row(p) for p in products)}</tbody></table></div><div class="empty" hidden><p>No matching products.</p><button class="btn clear">Clear filters</button></div></section>''','products')
def form(prefix=''):
    return f'''<form class="enquiry" id="enquiry-form" name="business-enquiry" method="POST" action="{prefix}thank-you.html" data-netlify="true" netlify-honeypot="website"><input type="hidden" name="form-name" value="business-enquiry"><p class="hp" aria-hidden="true"><label>Leave this field empty <input name="website" tabindex="-1" autocomplete="off"></label></p><h3>Make a business enquiry</h3><p class="form-note">Tell us what you need. Our team will help you take the next step.</p><div class="form-grid"><div class="field"><label for="name">Your name *</label><input id="name" name="name" required autocomplete="name" placeholder="Full name" maxlength="120"></div><div class="field"><label for="company">Company / organisation</label><input id="company" name="company" autocomplete="organization" placeholder="Organisation name" maxlength="160"></div><div class="field"><label for="email">Email address *</label><input id="email" name="email" type="email" autocomplete="email" required placeholder="you@company.com" maxlength="180"></div><div class="field"><label for="phone">Contact number</label><input id="phone" name="phone" type="tel" autocomplete="tel" placeholder="Your phone number" maxlength="25"></div><div class="field"><label for="city">City</label><input id="city" name="city" autocomplete="address-level2" placeholder="Your city" maxlength="120"></div><div class="field"><label for="interest">I'm interested in</label><select id="interest" name="interest"><option>Product information</option><option>Business partnership</option><option>Product catalogue</option><option>Other enquiry</option></select></div><div class="field full"><label for="message">Your message *</label><textarea id="message" name="message" required maxlength="4000" placeholder="How can we help?"></textarea></div></div><label class="consent"><input type="checkbox" name="consent" value="Agreed to be contacted about this enquiry" required><span>I agree to be contacted about this enquiry. <a class="text-link" href="{prefix}privacy.html">How we use enquiry details</a></span></label><button class="btn" type="submit">{icon('mail')}Send enquiry</button><p class="form-status" id="form-status" role="status" hidden></p></form>'''
def location(i,title,city,addr,phones):
 return f'''<article class="office" id="{city.lower()}"><div>{eyebrow(city)}<h2>{title} Office</h2>
 <div class="contactlist"><div>{icon("location")}{addr}</div>{phones}{email}<div>{icon('time')}Working hours: 9 am – 8 pm</div></div>
 {cta('Open in Google Maps','https://www.google.com/maps/search/?api=1&amp;query='+quote(addr),'outline')}</div>
 <iframe src="{e(maps[i])}" title="{city} office map" loading="lazy" allowfullscreen referrerpolicy="no-referrer"></iframe></article>'''
offices=location(0,'Corporate','Surat',office,tel())+location(1,'Registered','Baramati',second,tel('9881439013')+tel('9923429697'))
page('contact.html','Contact',banner('Contact')+f'''<div class="wrap offices">{offices}</div><section class="section enquiryarea" id="enquiry"><div class="wrap">{form()}</div></section>''','contact')
for path,title,body in [
 ('privacy','Enquiry Privacy',f'<p>We use your contact details and message to respond to your enquiry. Please do not submit medical records or patient information. If you contact us through an email app or WhatsApp, your message is sent through that service. The office maps are hosted by Google. On Netlify, the enquiry form uses Netlify Forms.</p><p>For questions, write to <a href="mailto:{mail}">{mail}</a>.</p>'),
 ('thank-you','Thank You','<p>Your enquiry has been submitted.</p>'),
 ('404','Page Not Found','<p>This page is unavailable. You can return home or browse our product portfolio.</p>')]:
 base='/' if path=='404' else ''
 page(path+'.html',title,banner(title,2,base)+f'<section class="wrap section basic">{body}<div class="actions">{cta("Home",base+"index.html")}{cta("All Products",base+"products.html","outline")}</div></section>')
aliases=['Home','AboutUs','Orthopeidic','Gynaecology','Pediatricians','Physician','Contact']
redirects=[f'/{alias} /{key}.html 301' for alias,key in zip(aliases,names)]
redirects+=['/home /index.html 301']
redirects += [f'/{src} /{target} 301' for src,target in load(T/'redirects.json').items()]
write(D/'_redirects','\n'.join(redirects+['/* /404.html 404','']))
write(D/'sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join('<url><loc>https://www.pharmacdrugs.com/'+('' if p=='index.html' else p)+'</loc></url>\n' for p in created if p not in ('thank-you.html','404.html'))+'</urlset>\n')
print(f'{len(products)} unique products on {len(created)} pages.')
