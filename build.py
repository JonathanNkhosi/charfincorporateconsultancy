import os
EMAIL='charleneponda@yahoo.com'
PHONES=['+260575812574']
ADDR='187 Parirenyetwa road, Lusaka, Zambia'
SOCIAL={'Facebook':'','LinkedIn':''}  # add URLs or platforms here
NAV=[('index','Home'),('about','About Us'),('legal','Legal Practitioners'),('consultancy','Corporate Consultancy'),('contact','Contact')]
N={'legal':'Charfin Legal Practitioners','consultancy':'Charfin Corporate Consultancy'}
LOGO={'legal':'Charfin Legal Practitioners Logo_transparent','consultancy':'Charfin Gold  Diamond Consultancy Logo_transparent'}

def logo(k): return f'<a class="logo" href="{k}.html"><img src="assets/{LOGO[k]}.png" alt="{N[k]}"></a>'
def photo(n,desc,cls='',a='left'):
    p=next((f'images/{n}{ext}' for ext in ('.png','.jpg','.jpeg','.webp') if os.path.exists(f'images/{n}{ext}')),f'images/{n}.jpg')
    if os.path.exists(p): return f'<div class="photo {cls}" data-a="{a}" role="img" aria-label="{desc}" style="background-image:url({p})"></div>'
    return f'<div class="photo {cls}" data-a="{a}"><span>Photo needed: {desc}<br><code>{p}</code></span></div>'
def btn(h,t,c=''): return f'<a class="btn {c}" href="{h}" data-a="up">{t}</a>'
def sec(h,b,c=''): return f'<section class="{c}"><div class="wrap"><h2 data-a="up">{h}</h2>{b}</div></section>'
def items(l,a='up'): return '<ul class="list">'+''.join(f'<li data-a="{a}">{x}</li>' for x in l)+'</ul>'
def todo(t): return f'<p class="todo" data-a="up">To be confirmed: {t}</p>'

def page(key,title,body):
    nav=''.join(f'<a href="{k}.html"'+(' aria-current="page"' if k==key else '')+f'>{t}</a>' for k,t in NAV)
    soc=''.join(f'<li><a href="{u}">{n}</a></li>' if u else f'<li>{n} (link to come)</li>' for n,u in SOCIAL.items())
    contact=f'<a href="mailto:{EMAIL}">{EMAIL}</a><br>'+''.join(f'<a href="tel:{phone.replace(" ","")}">{phone}</a><br>' for phone in PHONES)+ADDR
    open(key+'.html','w',encoding='utf-8').write(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} | Charfin</title>
<meta name="description" content="Charfin Legal Practitioners and Charfin Corporate Consultancy: two independent entities.">
<script>document.documentElement.className='js'</script><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Marcellus&family=Source+Sans+3:wght@400;600&display=swap"><link rel="stylesheet" href="style.css"></head><body>
<a class="skip" href="#main">Skip to content</a><div class="site-loader" id="site-loader" role="status" aria-label="Loading Charfin"><div class="loader-brands">{logo('legal')}<i></i>{logo('consultancy')}</div><p class="loader-welcome">Welcome to Charfin</p><p class="loader-tagline">Two independent firms. One shared website.</p><p class="loader-status">Loading your page</p><span class="loader-track" aria-hidden="true"><span></span></span></div><header><div class="brands">{logo('legal')}<i></i>{logo('consultancy')}</div>
<button class="menu" aria-expanded="false" aria-controls="nav" aria-label="Open menu"><span class="menu-label">Menu</span><span class="menu-icon" aria-hidden="true"><i></i><i></i><i></i></span></button><nav id="nav" aria-label="Main navigation">{nav}</nav></header><main id="main">{body}</main>
<footer><div class="wrap cols"><div>{logo('legal')}{logo('consultancy')}</div><div><h3>Pages</h3>{''.join(f'<a href="{k}.html">{t}</a><br>' for k,t in NAV)}</div>
<div><h3>Contact both entities</h3>{contact}</div><div><h3>Follow</h3><ul>{soc}</ul></div></div><p class="wrap">© 2026 Charfin Legal Practitioners and Charfin Corporate Consultancy</p></footer><script src="main.js"></script></body></html>'''.replace('><', '>\n<'))

LEGAL=[('Litigation and legal advisory',['Civil and commercial litigation','Criminal defense','Contract and corporate disputes','Employment and labour matters','Arbitration and mediation','Regulatory and compliance advisory','Risk management and legal audits']),
('Conveyancing',['Property transfers and registrations','Land title verifications','Lease agreements and assignments','Mortgages and debentures','Sale and purchase agreements','Land due diligence and compliance','Property development advisory']),
('Mining and energy sector',['Mining rights and licensing','Mining transactions and partnerships','Environmental and statutory compliance','Due diligence','Mining-related disputes']),
('Legislative drafting',['Drafting legal instruments','Review of policies and regulations','Legislative interpretation']),
('Debt collection',['Demand letters','Repayment negotiations','Debt recovery processes','Court action and judgment enforcement'])]
CONS=['Alternative dispute resolution','Commercial and corporate advisory','Conveyancing','Company secretarial services','Tax advisory','Corporate governance advisory','Mining regulations','Immigration laws','General legal advisory','Research and advisory']
INTRO={'legal':'A client-focused law firm serving individuals, businesses and public institutions with litigation, conveyancing, legislative drafting and mining sector advisory.',
'consultancy':'Legal advisory in Zambia for local and international clients across corporate, tax, conveyancing, mining, immigration and regulatory matters.'}
HEAD={'legal':'Pioneering progress','consultancy':'Advocacy Centre of Excellence'}

def enquire(k): return f'contact.html?type={k}'
slides=''.join(f'<article class="slide{" on" if i==0 else ""}">{photo("hero-"+k,"Gavel, scales and legal books" if k=="legal" else "Legal books with the Zambian flag","bg","none")}<div class="copy"><p>{N[k]}</p><h{1 if i==0 else 2}>{HEAD[k]}</h{1 if i==0 else 2}><p>{INTRO[k]}</p><a class="btn" href="{enquire(k)}">Make an enquiry</a></div></article>' for i,k in enumerate(N))
cards='<div class="two">'+''.join(f'<article class="card" data-a="{a}">{logo(k)}{photo(k+"-card","Gavel, scales and legal books" if k=="legal" else "Law books with the Zambian flag",a="zoom")}<p>{INTRO[k]}</p>{btn(k+".html","View "+N[k])}</article>' for k,a in zip(N,['left','right']))+'</div>'
services=f'<div class="two"><div><h3>{N["legal"]}</h3>{items([t for t,_ in LEGAL],"left")}{btn("legal.html","All legal services","line")}</div><div><h3>{N["consultancy"]}</h3>{items(CONS[:5],"right")}{btn("consultancy.html","All consultancy services","line")}</div></div>'
about='<p data-a="up">Charfin Legal Practitioners serves individuals, businesses and public institutions with practical legal solutions, drawing on experience in Zambia’s legal and regulatory landscape.</p><p data-a="up">Charfin Corporate Consultancy provides legal advisory services in Zambia to local and international clients, with experience across a range of sectors.</p>'
def value_cards(entries):
    return '<div class="value-list">'+''.join(f'<article class="value-card"><span class="value-index">{i:02}</span><h4>{title}</h4><p>{description}</p></article>' for i,(title,description) in enumerate(entries,1))+'</div>'

legal_values=[('Experience','Practical, strategic and effective legal solutions informed by legal and industry experience.'),('Client Focus','Tailored strategies based on each client’s goals, challenges and priorities.'),('Excellence','High professional standards in every matter.'),('Empowerment','Clear legal guidance that helps clients make informed decisions.')]
consultancy_values=[('Integrity','Honesty in dealings and fulfilling promises to clients.'),('Strive for Excellence','Doing the right thing for clients, improving continuously and taking pride in the work.'),('Customer Focus','Keeping commitment to customers at the heart of the consultancy.')]
values=f'<div class="values-board"><div class="values-entity"><h3>{N["legal"]}</h3>{value_cards(legal_values)}</div><div class="values-entity"><h3>{N["consultancy"]}</h3>{value_cards(consultancy_values)}</div></div>'
cta=sec('Tell us what you need',f'<p data-a="up">Choose the legal practice, the consultancy, or send a general enquiry.</p>{btn("contact.html","Contact Charfin")}','cta')

page('index','Home',f'<div class="hero" aria-roledescription="carousel">{slides}<div class="ctrl"><button data-step="-1" aria-label="Previous slide">‹</button><button class="dot" aria-label="Show slide 1"></button><button class="dot" aria-label="Show slide 2"></button><button data-step="1" aria-label="Next slide">›</button><button class="pause" aria-label="Pause slideshow"></button></div></div>'
 +sec('About Charfin',about+btn('about.html','Learn more','line'))+sec('Our entities',cards,'tint')+sec('Our services',services)+sec('Our core values',values,'tint')
 +sec('Why choose Charfin',items(['Two focused entities, each with its own identity','Legal and consultancy services reachable through one contact point','Coverage that includes mining, property, compliance and investment matters']))+cta)
page('about','About Us',sec('About Us',about,'top')+''.join(sec(N[k],f'<div class="two {"flip" if i else ""}">{photo("about-"+k,"Gavel and law book" if k=="legal" else "Business meeting",a="right" if i else "left")}<div>{logo(k)}<p data-a="up">{INTRO[k]}</p>{btn(k+".html","View services","line")}</div></div>','tint' if i==0 else '') for i,k in enumerate(N))+sec('Our core values',values,'tint')+cta)
areas=''.join(f'<details data-a="{"left" if i%2==0 else "right"}"{" open" if i==0 else ""}><summary>{t}</summary>{items(l)}</details>' for i,(t,l) in enumerate(LEGAL))
page('legal',N['legal'],sec(N['legal'],f'<div class="two"><div><p data-a="up">{INTRO["legal"]}</p>{btn(enquire("legal"),"Make a legal enquiry")}</div>{photo("legal-intro","Gavel and law book",a="right")}</div>','top')
 +sec('Practice areas',areas,'tint')+sec('Mining, energy and property',photo('legal-mining','Mining site in Ghana','wide','reveal'))+sec('Discuss a legal matter',btn(enquire('legal'),'Make a legal enquiry'),'cta'))
page('consultancy',N['consultancy'],sec(N['consultancy'],f'<div class="two flip">{photo("consultancy-intro","African business meeting")}<div><p data-a="up">{INTRO["consultancy"]}</p>{btn(enquire("consultancy"),"Make a consultancy enquiry")}</div></div>','top')
 +sec('Our goal','<p data-a="up">The consultancy aims to provide quality legal services and considers client trust the foundation of the firm.</p>','tint')+sec('Areas of expertise',items(CONS),'')+sec('Investment advisory platform',f'<div class="two"><div><p data-a="up">Charfin provides a private and public business networking platform connecting investors with projects seeking investment across both sectors.</p><p data-a="up">The consultancy engages with relevant government institutions and advises clients on how to approach investments in specified private or public sector markets.</p>{btn(enquire("consultancy"),"Ask about the platform")}</div>{photo("investment","Business meeting",a="reveal")}</div>','invest'))
opts=''.join(f'<option value="{v}">{t}</option>' for v,t in [('','Choose one'),('legal','Legal Practitioners'),('consultancy','Corporate Consultancy'),('general','General Enquiry')])
fields=''.join(f'<label>{t}<input name="{n}" type="{y}" required></label>' for n,t,y in [('name','Full name','text'),('email','Email address','email'),('phone','Phone number','tel')])
phone_links='<br>'.join(f'<a href="tel:{phone.replace(" ", "")}">{phone}</a>' for phone in PHONES)
page('contact','Contact',sec('Contact us',f'<div class="two"><form data-endpoint="" data-email="{EMAIL}">{fields}<label>Enquiry type<select name="type" required>{opts}</select></label><label>Subject<input name="subject" required></label><label>Message<textarea name="message" rows="5" required></textarea></label><button class="btn">Send enquiry</button><p role="status"></p></form><div data-a="right"><p>Both entities share these contact details.</p><p><a href="mailto:{EMAIL}">{EMAIL}</a><br>{phone_links}<br>{ADDR}</p></div></div>','top'))
