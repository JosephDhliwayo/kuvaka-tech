"""Builds the simplified glassmorphism kuvaka.tech index.html. Usage: python build_kuvaka.py OUT"""
import sys, re

WA1 = "https://wa.me/12035034159"
WA2 = "https://wa.me/263775327671"

def esc(t):
    return t.replace("&", "&amp;")

CHECK = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M4 12l5 5L20 6" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ARROW = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M7 17L17 7M9 7h8v8" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CHEV = '<svg class="chev" width="16" height="16" viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M6 9l6 6 6-6" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
WA_ICON = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7.9 20A9 9 0 1 0 4 16.1L2 22z"/><path d="M9.5 8.8c0 3.2 2.5 5.7 5.7 5.7l1-1.4-1.9-1-.9.7a3.6 3.6 0 0 1-2.2-2.2l.7-.9-1-1.9z"/></svg>'

ICONS = {
 "ai": '<rect x="6" y="6" width="12" height="12" rx="3" stroke="currentColor" stroke-width="1.7"/><circle cx="9.5" cy="11" r="1.1" fill="currentColor"/><circle cx="14.5" cy="11" r="1.1" fill="currentColor"/><path d="M9 15h6" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/><path d="M12 3v3M12 18v3M3 12h3M18 12h3" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>',
 "shield": '<path d="M12 2l7 3v6c0 5-3.5 8.5-7 10-3.5-1.5-7-5-7-10V5l7-3z" stroke="currentColor" stroke-width="1.7"/><path d="M8.5 12.2l2.4 2.4 4.6-4.9" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>',
 "code": '<rect x="3" y="5" width="18" height="14" rx="2" stroke="currentColor" stroke-width="1.7"/><path d="M8 9l-2.5 3L8 15M16 9l2.5 3L16 15M13.5 8l-3 8" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>',
 "camera": '<rect x="3" y="6" width="14" height="10" rx="2" stroke="currentColor" stroke-width="1.7"/><circle cx="10" cy="11" r="3" stroke="currentColor" stroke-width="1.5"/><path d="M19 9v6M21.5 10v4" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/>',
 "wifi": '<path d="M2 8.5a15 15 0 0 1 20 0" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/><path d="M5.5 12.5a10 10 0 0 1 13 0" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/><path d="M9 16.3a5 5 0 0 1 6 0" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/><circle cx="12" cy="19.3" r="1.4" fill="currentColor"/>',
 "biz": '<path d="M4 21V9l8-5 8 5v12" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/><path d="M9 21v-6h6v6" stroke="currentColor" stroke-width="1.7"/>',
 "school": '<path d="M22 10L12 4 2 10l10 6 10-6z" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/><path d="M6 12.5V18c2 1.3 10 1.3 12 0v-5.5" stroke="currentColor" stroke-width="1.7"/>',
 "home": '<path d="M4 11.5L12 4l8 7.5" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/><path d="M6 10v10h12V10" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/>',
 "farm": '<path d="M3 20c3-8 6-11 9-11s6 3 9 11" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/><circle cx="12" cy="7" r="3" stroke="currentColor" stroke-width="1.7"/>',
 "people": '<circle cx="9" cy="8" r="3" stroke="currentColor" stroke-width="1.7"/><path d="M3 20c0-3.5 2.7-6 6-6s6 2.5 6 6" stroke="currentColor" stroke-width="1.7"/><path d="M16 4.5c1.7.4 3 2 3 3.9 0 1.9-1.3 3.5-3 3.9M19 14.3c1.8.6 3 2.3 3 4.2v1.5" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>',
 "star": '<path d="M12 3l2.5 5.1 5.6.8-4 3.9 1 5.6-5.1-2.7-5.1 2.7 1-5.6-4-3.9 5.6-.8L12 3z" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/>',
 "headset": '<path d="M4 13v-1a8 8 0 0 1 16 0v1" stroke="currentColor" stroke-width="1.7"/><rect x="2.5" y="13" width="5" height="6" rx="2" stroke="currentColor" stroke-width="1.7"/><rect x="16.5" y="13" width="5" height="6" rx="2" stroke="currentColor" stroke-width="1.7"/>',
 "award": '<circle cx="12" cy="9" r="6" stroke="currentColor" stroke-width="1.7"/><path d="M8.5 14l-1.5 7 5-2.5 5 2.5-1.5-7" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/>',
 "globe": '<circle cx="12" cy="12" r="8.5" stroke="currentColor" stroke-width="1.6"/><path d="M3.5 12h17M12 3.5c2.5 2.5 2.5 14.5 0 17M12 3.5c-2.5 2.5-2.5 14.5 0 17" stroke="currentColor" stroke-width="1.4"/>',
 "layers": '<path d="M12 3l9 5-9 5-9-5 9-5z" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/><path d="M3 13l9 5 9-5" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/>',
}
def icon(name, size=22):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" aria-hidden="true">{ICONS[name]}</svg>'

# ---------------- services ----------------
SERVICES = [
 ("ai", "ai", "AI &amp; Automation", "Let software handle the repetitive work: chatbots, assistants, quotes and workflows.", "From $100", [
   ("WhatsApp business chatbot", "Answers FAQs, takes orders and routes urgent messages to a human.", "From $120 + $20/month"),
   ("AI customer-support assistant", "Trained on your business info to handle common queries 24/7.", "From $250"),
   ("Automated quotations &amp; invoicing", "Turn a form or chat message into a ready quote or invoice.", "From $150"),
   ("Appointment &amp; booking system", "Online booking with reminders, synced to your calendar.", "From $100"),
   ("Document processing automation", "Extract and organize data from forms, receipts or records.", "Custom quote"),
   ("Workflow automation", "Connect the tools you already use so information moves itself.", "Custom quote"),
 ], None),
 ("cybersecurity", "shield", "Cybersecurity", "Practical protection for homes, businesses and institutions.", "From $20", [
   ("Home Basic", "Adult-content and malware blocking, family-safe DNS, protected router admin.", "$20 setup"),
   ("Family Plus", "Everything in Home Basic, separate kids and parent profiles, 30 days of follow-up.", "$35 setup"),
   ("Business &amp; institutions", "Security assessment, custom blocklists, guest networks, staff training.", "From $60"),
   ("Website security checkup", "SSL, login protection and basic malware checks.", "From $40"),
   ("Business security assessment", "Network, devices and habits reviewed, with a plain-language report.", "From $80"),
   ("Cloud backup setup", "Automatic backups for critical business files and records.", "From $30 + monthly"),
   ("Managed Wi-Fi &amp; security care", "Ongoing filter updates, network checks and priority support.", "From $15/month"),
 ], "No protection is unbeatable. We sell this as risk reduction, not an absolute guarantee."),
 ("software", "code", "Websites, Apps &amp; Software", "Websites, online stores, mobile apps and business systems built for how local businesses work.", "From $150", [
   ("Starter business website", "Up to 5 pages, mobile-friendly, WhatsApp and contact integration.", "From $150"),
   ("E-commerce store", "Online shop with product catalogue, cart and payments.", "From $350"),
   ("Business management system", "Customers, inventory and invoicing in one dashboard.", "From $500"),
   ("Mobile app", "Custom Android and iOS app for your business or service.", "Custom quote"),
   ("Custom software", "Systems for workflows off-the-shelf tools can't handle.", "Custom quote"),
   ("Website care &amp; maintenance", "Updates, backups, uptime monitoring and small content changes.", "From $20/month"),
 ], None),
 ("smart", "camera", "Smart Technology", "CCTV, access control, smart homes, solar internet and fleet tracking.", "From $100", [
   ("CCTV installation", "IP cameras, NVR/DVR setup and remote viewing.", "From $120"),
   ("Smart access control", "Keypad, card or app entry for gates, offices and stores.", "From $150"),
   ("Smart home setup", "Smart lighting, plugs and voice control across your home.", "From $100"),
   ("Solar-powered internet", "Router and network setups that stay online through load-shedding.", "From $200"),
   ("GPS &amp; fleet tracking", "Vehicle and equipment tracking for farms and deliveries.", "Quote on request"),
 ], None),
 ("connectivity", "wifi", "Connectivity", "Wi-Fi and networks that just work, installed and supported.", "From $15", [
   ("Network installation", "Router, dish and access-point mounts, priced by difficulty.", "$30&ndash;60"),
   ("Wi-Fi extension", "Whole-home and office coverage, mesh and dead-zone fixes.", "$30&ndash;100"),
   ("Backup power", "UPS and solar-ready setups to stay online through outages.", "From $80"),
   ("Hotspot setup", "Shared Wi-Fi for guests and tenants, with vouchers and limits.", "From $40"),
   ("Relocation &amp; reinstallation", "Moving? We move and re-align your equipment.", "$25&ndash;45"),
   ("Ethernet &amp; network cabling", "Wired runs to TVs, PCs, offices and CCTV points.", "From $15/point"),
   ("Business networking", "Offices, access points, POS and printers on one network.", "Quote on request"),
   ("Troubleshooting &amp; service calls", "Slow Wi-Fi, drop-outs, cabling or poor equipment placement.", "$15 call-out"),
   ("Managed internet support", "Ongoing support for businesses, schools, farms and lodges.", "From $25/month"),
 ], "Equipment and internet service plans are separate. Your connection still needs an active plan from your provider; we help you pick the right one."),
]

def service_card(sid, ic, name, blurb, start, rows, note):
    items = "\n".join(f'            <li><div><p class="t">{t}</p><p class="d">{d}</p></div><span class="p">{p}</span></li>' for t, d, p in rows)
    note_html = f'\n          <p class="note">{note}</p>' if note else ""
    return f'''      <article class="glass service spot" id="{sid}">
        <div class="service-top">
          <span class="ic">{icon(ic)}</span>
          <span class="from">{start}</span>
        </div>
        <h3>{name}</h3>
        <p class="muted">{blurb}</p>
        <details>
          <summary>See services &amp; prices {CHEV}</summary>
          <ul class="price-list">
{items}
          </ul>{note_html}
        </details>
      </article>'''

# ---------------- projects ----------------
# (group, tag, name, url or None, status or None, subtitle or None)
# (group, tag, name, url, status, image or icon, description, shown url)
P = [
 ("apps","Rental marketplace app","Pekugara","https://www.pekugara.com",None,"pekugara","Zimbabwe's award-winning rental app. Renters find verified landlords, search the map, message or call, and pay by EcoCash.","pekugara.com"),
 ("apps","Jobs &amp; scholarships","ApplyAndRise","https://applyandrise.com",None,"applyandrise","Jobs and scholarships in one place, with AI help on applications and step-by-step guides for study and work in Germany and Canada.",None),
 ("apps","Radio, podcasts &amp; news","On Point Meta Media","https://onpointmetamedia.com",None,"onpoint","A live online radio station, podcasts and a daily news site for a growing media house.",None),
 ("apps","Betting platform","Head2Head","https://head2head-zeta.vercel.app",None,"head2head","Person-to-person bets on football, basketball, rugby and cricket. Challenge a friend by link; the winner takes the pot.",None),
 ("apps","Student app","Campus Circle","https://campus-circle-snowy.vercel.app",None,"campuscircle","Students post small plans, like lunch, study sessions or a game, and others ask to join. Includes chat and an installable app.",None),
 ("apps","Dating platform","Global Social Affair","https://global-social-affair.vercel.app",None,"gsa","International dating with profiles, discovery filters, mutual matches, chat, blocking and reporting.",None),
 ("apps","WhatsApp fintech bot","WhatsApp Transfer Bot","https://whatsapp-transfer-bot.vercel.app",None,"transferbot","Deposits, withdrawals and wallet exchanges handled over WhatsApp, via EcoCash, InnBucks and OneMoney.",None),
 ("apps","News website","The Frontline","https://thefrontlinezw.com",None,"frontline","A Zimbabwean news site with breaking stories, categories and a newsroom dashboard for editors.",None),
 ("systems","Retail management","Gata Gadgets","https://gatagadgets.store",None,"gata","Receipts, stock, staff and profit reports for an electronics store, live from any device.",None),
 ("systems","Restaurant website &amp; POS","Supasave Grill","https://supasave-grill.vercel.app",None,"supasave","A grill's website plus a staff system for sales, kitchen orders, stock, shifts and reports across branches.",None),
 ("systems","Hosting billing","Kuvaka Admin",None,"Private","kuvakaadmin","Our own billing system: monthly payments, a client portal, reminders, and sites that pause when unpaid and return when paid.","Internal system"),
 ("systems","Car trading app","Beta Motors",None,"Private","betamotors","Deal tracker for a car-trading business: leads, stock and profit, installable on phones.","Private client system"),
 ("systems","AI threat detection","AURA",None,"Research","aura","Machine learning that scores risky user behaviour on a live rental platform. An MSc cybersecurity capstone.","Research project"),
 ("systems","Trading bot","Mukoko Trading Bot",None,"Private","mukoko","Automated MetaTrader 5 trading with rule-based entries, risk sizing, backtests and annotated charts for every trade.","Private system"),
 ("web","Agency website","Global Website Solutions","https://globalwebsitesolutions.com",None,"gws","Website for a web design and branding studio, built to win new clients.",None),
 ("web","Company website","Wellstar Drilling","https://wellstardrilling.com",None,"wellstar","Borehole drilling company with service pages, a project gallery and an admin to keep it fresh.",None),
 ("web","Company website","Absolute Energy","https://absoluteeneergy.com",None,"absolute","Solar energy and water solutions provider, with products, services and quote requests.",None),
 ("web","Company website","Daystar Energy","https://daystareneergy.com",None,"daystar","Clean, reliable energy for Zimbabwe: products, engineering services and project work.",None),
 ("web","E-commerce store","Money Saver Appliances","https://moneysaverappliances.com",None,"moneysaver","Appliance store in Florida with a full catalogue and a real Shopify-backed cart and checkout.",None),
 ("web","Nonprofit website","Prayer Movement International","https://prayermovementinternational.org",None,"prayer","Ministry website with events, teaching and online giving.",None),
 ("web","Church website","Bethel International Ministries","https://bethel-international-ministries.vercel.app",None,"bethel","Church site with service times that update themselves, the latest sermon from YouTube, and online giving.","bethel-international-ministries.vercel.app"),
 ("web","School website","High Mount College","https://highmountcollege.com",None,"highmount","ZIMSEC, Cambridge, ACCA and short courses in Harare, with clear course pages and enquiries.",None),
 ("web","Agency website","Creative Collective Co.","https://www.creativecollectivecoo.com",None,"creative","Bold website for a New York creative and digital marketing studio.",None),
 ("web","Company website","HatchGrow Poultry","https://hatchgrow-poultry.vercel.app",None,"hatchgrow","Custom egg hatching and day-old chicks in Chiredzi, with orders by WhatsApp.",None),
 ("web","Company website","Halo Mirrors","https://halo-mirrors.vercel.app",None,"halo","Mirrors cut and installed in Harare, with a gallery and quick WhatsApp quotes.",None),
 ("web","Poetry website","Beth Poetry","https://beth-poetry.vercel.app",None,"bethpoetry","Editorial poetry site with animated scenes and an admin where the poet publishes new work.",None),
 ("events","Wedding website","Mercy &amp; Tinashe Wedding","https://mercy-tinashe.vercel.app",None,"mercytinashe","Wedding invitation with a tap-to-open seal, music, countdown, gallery and RSVP by WhatsApp.",None),
 ("events","Event website","Anotida &amp; Andrea Lobolo","https://anotida-andrea.vercel.app",None,"lobolo","Lobolo luncheon invitation with a live countdown, event details, dress colours and RSVP.",None),
 ("events","Invitation website","Wedding Invitation Demo","https://codewithjoe-wedding.vercel.app",None,"weddingdemo","A sample invitation that shows couples what their own wedding site can look like.",None),
 ("soon","Model agency website","OP Modeling Agency",None,"Coming soon","opmodeling","Animated website for a Gweru modeling agency, with talent applications and client bookings.","Gweru"),
 ("soon","Council portal","Chiredzi Connect",None,"Coming soon","@biz","Residents report problems to the town council and follow them through to a fix.","Chiredzi Town Council"),
 ("soon","School management","Melbourne Academy SMS",None,"Coming soon","@school","Students, attendance, grades and fees in one system for a school in Chiredzi.","Chiredzi"),
 ("soon","Football club website","Johannes Academy",None,"Coming soon","@people","Football academy profile with programs, coaches, fixtures and player registration.","Player registration"),
 ("soon","Printing &amp; branding","Flux Slym",None,"Coming soon","fluxslym","Printing and branding company with two branches in Harare, from business cards to branded gazebos.","Harare"),
 ("soon","WhatsApp fintech bot","WhatsApp Remit Bot",None,"Coming soon","@globe","Instant PayPal and EcoCash exchange quotes, right inside WhatsApp.","PayPal and EcoCash"),
 ("soon","Billing system","CodewithJoe Admin",None,"Coming soon","@layers","Client billing with automatic monthly card payments for our US web work.","Automatic card payments"),
]
FILTERS = [("all","All"),("apps","Apps &amp; platforms"),("systems","Business systems"),("web","Websites"),("events","Events"),("soon","Coming soon")]

def media(img, name):
    if img.startswith("@"):
        return f'<div class="shot ph"><span class="ph-ic">{icon(img[1:], 40)}</span></div>'
    return f'<div class="shot"><img src="images/work/{img}.webp" alt="{name} screenshot" width="800" height="500" loading="lazy" decoding="async"></div>'

def project(g, tag, name, url, status, img, desc, shown):
    pill = f'<span class="pill">{status}</span>' if status else ""
    if url:
        shown = shown or re.sub(r'^https?://(www\.)?', '', url).rstrip('/')
        return f"""        <a class="glass proj tilt" data-g="{g}" href="{url}" target="_blank" rel="noopener">
          {media(img, name)}
          <div class="body"><span class="tag">{tag}</span><h3>{name}</h3><p>{desc}</p><span class="sub">{shown} {ARROW}</span></div>
          <span class="glare"></span>
        </a>"""
    return f"""        <div class="glass proj tilt static" data-g="{g}">
          {media(img, name)}{pill}
          <div class="body"><span class="tag">{tag}</span><h3>{name}</h3><p>{desc}</p><span class="sub">{esc(shown)}</span></div>
          <span class="glare"></span>
        </div>"""

built = sum(1 for p in P if p[0] != "soon")
soon = sum(1 for p in P if p[0] == "soon")

FEATURED = [
 ("Rental marketplace app", "Pekugara", "https://www.pekugara.com", "pekugara.com", "pekugara",
  "Zimbabwe's rental app connecting renters with verified landlords, on iOS and Android, used by more than a thousand people.",
  ["Verified listings, map search and an AI housing assistant", "In-app messaging, calling and reviews", "30-day pass paid by EcoCash, lower price for students"],
  "1st Runner Up, Upcoming Mobile App, Zimbabwe ICT Excellence Awards 2026"),
 ("Retail management platform", "Gata Gadgets", "https://gatagadgets.store", "gatagadgets.store", "gata",
  "One system for an electronics store: sales, stock, staff and reports, live from any device.",
  ["Receipts with split payments, including EcoCash", "Real-time inventory with low-stock alerts", "Staff clock-in, commission and profit reports"], None),
 ("E-commerce storefront", "Money Saver Appliances", "https://moneysaverappliances.com", "moneysaverappliances.com", "moneysaver",
  "Online store for a family-owned appliance shop in Florida, with a real Shopify-backed cart.",
  ["Product catalogue with search and filters", "Live cart and checkout", "Same-day delivery and repair booking"], None),
]
def featured(tag, name, url, shown, img, desc, bullets, award):
    lis = "".join(f"<li>{CHECK}{b}</li>" for b in bullets)
    aw = f'<p class="award">{icon("award", 16)}{award}</p>' if award else ""
    return f"""      <article class="glass feat tilt">
        {media(img, name)}
        <div class="body">
          <span class="tag">{tag}</span>
          <h3>{name}</h3>
          {aw}
          <p class="muted">{desc}</p>
          <ul class="ticks">{lis}</ul>
          <a class="link" href="{url}" target="_blank" rel="noopener">Visit {shown} {ARROW}</a>
        </div>
        <span class="glare"></span>
      </article>"""

SEGMENTS = [("biz","Businesses","Websites, networks, security and automation."),
            ("school","Schools","Connectivity, safe student internet and admin systems."),
            ("home","Homes","Fast internet, smart security and parental controls."),
            ("farm","Farms","Off-grid internet, tracking and remote monitoring."),
            ("people","NGOs","Dependable connectivity and lean digital tools.")]

STARTER = ["Professional website", "Domain &amp; business email", "WhatsApp business integration", "Basic cybersecurity setup", "Cloud backup", "Ongoing technical support"]

CSS = r"""
  :root{
    --bg-1:#070f24; --bg-2:#0d1b3d; --bg-3:#16306b;
    --ink:#f3f6fb; --ink-soft:#b4c1d8; --ink-faint:#8696b3;
    --accent:#60a5fa; --accent-strong:#3b82f6; --accent-deep:#1d4ed8; --gold:#fbbf24;
    --glass:rgba(255,255,255,0.06); --glass-strong:rgba(255,255,255,0.09);
    --edge:rgba(255,255,255,0.14); --edge-soft:rgba(255,255,255,0.08);
    --radius:22px;
  }
  *{ box-sizing:border-box; }
  html{ scroll-behavior:smooth; -webkit-text-size-adjust:100%; scroll-padding-top:96px; }
  body{
    margin:0; color:var(--ink); line-height:1.55;
    font-family:'Geist',-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
    -webkit-font-smoothing:antialiased;
    background:linear-gradient(160deg,var(--bg-1) 0%,var(--bg-2) 50%,var(--bg-3) 100%) fixed;
    min-height:100vh;
  }
  /* soft glows behind the glass */
  .glows{ position:fixed; inset:0; z-index:-1; overflow:hidden; pointer-events:none; }
  .glows span{ position:absolute; border-radius:50%; filter:blur(90px); opacity:.55; }
  .glows .g1{ width:520px; height:520px; left:-140px; top:-120px; background:#2563eb; opacity:.42; }
  .glows .g2{ width:460px; height:460px; right:-120px; top:30%; background:#0ea5e9; opacity:.22; }
  .glows .g3{ width:560px; height:560px; left:25%; bottom:-260px; background:#1e40af; opacity:.45; }
  img,svg{ display:block; max-width:100%; }
  a{ color:inherit; }
  h1,h2,h3{ margin:0; font-weight:800; letter-spacing:-0.025em; text-wrap:balance; }
  p{ margin:0; }
  .wrap{ max-width:1160px; margin:0 auto; padding:0 clamp(20px,5vw,48px); }
  .muted{ color:var(--ink-soft); }
  .eyebrow{ font-size:.74rem; font-weight:700; letter-spacing:.16em; text-transform:uppercase; color:var(--accent); }

  .glass{
    background:linear-gradient(180deg,var(--glass-strong),var(--glass));
    border:1px solid var(--edge);
    border-radius:var(--radius);
    backdrop-filter:blur(18px) saturate(140%); -webkit-backdrop-filter:blur(18px) saturate(140%);
    box-shadow:inset 0 1px 0 rgba(255,255,255,.10), 0 24px 48px -28px rgba(2,6,23,.8);
  }

  .spot{ position:relative; }
  .spot::after{ content:""; position:absolute; inset:-1px; border-radius:inherit; pointer-events:none; opacity:0; transition:opacity .3s; padding:1px;
    background:radial-gradient(300px circle at var(--mx,50%) var(--my,50%),rgba(147,197,253,.55),transparent 60%);
    -webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0); -webkit-mask-composite:xor; mask-composite:exclude; }
  @media (hover:hover){ .spot:hover::after{ opacity:1; } }
  .btn{
    display:inline-flex; align-items:center; justify-content:center; gap:10px;
    font:inherit; font-weight:700; font-size:.98rem; padding:14px 24px; border-radius:999px;
    text-decoration:none; border:1px solid transparent; cursor:pointer;
    transition:transform .18s ease, box-shadow .18s ease, background .18s ease, border-color .18s ease;
  }
  .btn:focus-visible, a:focus-visible, summary:focus-visible, button:focus-visible{ outline:2px solid var(--accent); outline-offset:3px; }
  .btn-primary{ background:linear-gradient(90deg,var(--accent-deep),var(--accent-strong)); color:#fff; box-shadow:0 18px 40px -18px rgba(37,99,235,.9); }
  .btn-glass{ background:rgba(255,255,255,.06); border-color:var(--edge); color:var(--ink); backdrop-filter:blur(12px); -webkit-backdrop-filter:blur(12px); }
  .btn-sm{ padding:10px 18px; font-size:.88rem; }
  @media (hover:hover){
    .btn:hover{ transform:translateY(-2px); }
    .btn-glass:hover{ border-color:rgba(255,255,255,.3); background:rgba(255,255,255,.1); }
  }

  /* header */
  .site-header{ position:sticky; top:14px; z-index:30; margin-top:14px; }
  /* cover the strip above the floating header so scrolled content doesn't peek through */
  body::before{ content:""; position:fixed; top:0; left:0; right:0; height:34px; z-index:29; pointer-events:none; background:linear-gradient(160deg,var(--bg-1) 0%,var(--bg-2) 50%,var(--bg-3) 100%) fixed; -webkit-mask-image:linear-gradient(#000 14px,transparent); mask-image:linear-gradient(#000 14px,transparent); }
  .site-header .bar{ background:linear-gradient(180deg,rgba(18,34,74,.92),rgba(10,22,52,.9)); backdrop-filter:blur(22px) saturate(150%); -webkit-backdrop-filter:blur(22px) saturate(150%); }
  .bar{ display:flex; align-items:center; justify-content:space-between; gap:16px; padding:10px 10px 10px 16px; border-radius:999px; }
  .logo{ display:flex; align-items:center; gap:10px; text-decoration:none; }
  .logo img{ height:40px; width:auto; }
  @media (max-width:420px){ .logo img{ height:34px; } }
  .nav{ display:flex; gap:4px; list-style:none; margin:0; padding:0; }
  .nav a{ display:block; padding:8px 14px; border-radius:999px; text-decoration:none; font-size:.92rem; font-weight:600; color:var(--ink-soft); transition:background .15s, color .15s; }
  @media (hover:hover){ .nav a:hover{ background:rgba(255,255,255,.08); color:var(--ink); } }
  .bar-actions{ display:flex; align-items:center; gap:8px; }
  .menu-btn{ display:none; width:42px; height:42px; border-radius:50%; border:1px solid var(--edge); background:rgba(255,255,255,.06); color:var(--ink); align-items:center; justify-content:center; cursor:pointer; }
  .menu-btn .x{ display:none; }
  .menu-btn[aria-expanded="true"] .x{ display:block; }
  .menu-btn[aria-expanded="true"] .m{ display:none; }
  .mobile-nav{ display:none; list-style:none; margin:10px 0 0; padding:8px; }
  .mobile-nav.open{ display:block; }
  .mobile-nav a{ display:block; padding:12px 14px; border-radius:14px; text-decoration:none; font-weight:600; }
  @media (max-width:860px){
    .nav{ display:none; } .menu-btn{ display:inline-flex; }
    .bar-actions .btn{ display:none; }
  }

  main > section.wrap{ margin-top:clamp(64px,9vw,112px); }
  .head{ max-width:640px; margin-bottom:clamp(26px,4vw,40px); }
  .head h2{ font-size:clamp(1.7rem,3.4vw,2.4rem); margin-top:10px; }
  .head p.muted{ margin-top:12px; font-size:1.04rem; }

  /* hero */
  main > section.wrap.hero{ margin-top:clamp(48px,8vw,96px); }
  .hero-grid{ display:grid; grid-template-columns:1.25fr .9fr; gap:clamp(28px,5vw,56px); align-items:center; }
  .hero h1{ font-size:clamp(2.3rem,5.4vw,3.9rem); line-height:1.04; margin-top:16px; }
  .hero h1 .soft{ display:block; background:linear-gradient(90deg,#93c5fd,#60a5fa 60%,#a5b4fc); -webkit-background-clip:text; background-clip:text; color:transparent; }
  .hero .lede{ margin-top:20px; font-size:clamp(1.02rem,1.6vw,1.15rem); max-width:54ch; }
  .hero-cta{ display:flex; flex-wrap:wrap; gap:12px; margin-top:30px; }
  .stats{ padding:10px; display:grid; gap:8px; }
  .stat{ display:flex; align-items:center; gap:14px; padding:16px; border-radius:16px; background:rgba(255,255,255,.04); border:1px solid var(--edge-soft); }
  .stat .ic, .service .ic, .seg .ic, .why .ic{ width:44px; height:44px; flex-shrink:0; border-radius:12px; display:grid; place-items:center; color:var(--accent); background:rgba(96,165,250,.12); border:1px solid rgba(96,165,250,.22); }
  .stat b{ display:block; font-size:1.25rem; letter-spacing:-.02em; }
  .stat span{ display:block; font-size:.86rem; color:var(--ink-soft); }
  @media (max-width:900px){ .hero-grid{ grid-template-columns:1fr; } }

  /* services */
  .services{ display:grid; grid-template-columns:repeat(6,1fr); gap:16px; }
  .service{ grid-column:span 2; padding:24px; display:flex; flex-direction:column; gap:10px; }
  .service:nth-child(4), .service:nth-child(5){ grid-column:span 3; }
  .service-top{ display:flex; align-items:center; justify-content:space-between; margin-bottom:6px; }
  .from{ font-size:.8rem; font-weight:700; color:var(--accent); padding:5px 10px; border-radius:999px; background:rgba(96,165,250,.1); border:1px solid rgba(96,165,250,.2); }
  .service h3{ font-size:1.2rem; }
  details{ margin-top:auto; padding-top:8px; }
  summary{ list-style:none; cursor:pointer; display:inline-flex; align-items:center; gap:6px; font-weight:700; font-size:.92rem; color:var(--ink); padding:8px 0; }
  summary::-webkit-details-marker{ display:none; }
  .chev{ transition:transform .2s; }
  details[open] .chev{ transform:rotate(180deg); }
  .price-list{ list-style:none; margin:8px 0 0; padding:0; border-top:1px solid var(--edge-soft); }
  .price-list li{ display:flex; justify-content:space-between; gap:14px; padding:12px 0; border-bottom:1px solid var(--edge-soft); }
  .price-list .t{ font-weight:700; font-size:.93rem; }
  .price-list .d{ font-size:.84rem; color:var(--ink-soft); margin-top:2px; }
  .price-list .p{ font-size:.84rem; font-weight:700; color:var(--accent); white-space:nowrap; text-align:right; }
  .note{ margin-top:12px; font-size:.82rem; color:var(--ink-faint); }
  @media (max-width:980px){ .services{ grid-template-columns:1fr 1fr; } .service, .service:nth-child(4), .service:nth-child(5){ grid-column:span 1; } .service:nth-child(5){ grid-column:span 2; } }
  @media (max-width:640px){ .services{ grid-template-columns:1fr; } .service:nth-child(5){ grid-column:span 1; } .price-list li{ flex-direction:column; gap:4px; } .price-list .p{ text-align:left; } }

  /* who we serve */
  .segs{ display:grid; grid-template-columns:repeat(5,1fr); padding:8px; }
  .seg{ padding:18px 16px; display:flex; flex-direction:column; gap:10px; }
  .seg + .seg{ border-left:1px solid var(--edge-soft); }
  .seg h3{ font-size:1rem; }
  .seg p{ font-size:.88rem; color:var(--ink-soft); }
  @media (max-width:900px){ .segs{ grid-template-columns:1fr 1fr; } .seg + .seg{ border-left:0; } .seg{ border-top:1px solid var(--edge-soft); } .seg:nth-child(-n+2){ border-top:0; } }
  @media (max-width:520px){ .segs{ grid-template-columns:1fr; } .seg:nth-child(2){ border-top:1px solid var(--edge-soft); } }

  /* starter */
  .starter{ display:grid; grid-template-columns:1.4fr 1fr; gap:clamp(20px,4vw,40px); align-items:center; padding:clamp(26px,4.5vw,48px); position:relative; overflow:hidden; }
  .starter::before{ content:""; position:absolute; width:380px; height:380px; right:-80px; top:-120px; border-radius:50%; background:#3b82f6; filter:blur(100px); opacity:.35; z-index:-1; }
  .starter h2{ font-size:clamp(1.6rem,3.2vw,2.2rem); margin-top:10px; }
  .starter .muted{ margin-top:12px; }
  .ticks{ list-style:none; margin:18px 0 0; padding:0; display:grid; gap:10px; }
  .ticks li{ display:flex; gap:10px; align-items:flex-start; font-size:.94rem; }
  .ticks svg{ color:var(--accent); flex-shrink:0; margin-top:3px; }
  .starter .ticks{ grid-template-columns:1fr 1fr; }
  .price-card{ padding:26px; border-radius:18px; background:rgba(255,255,255,.06); border:1px solid var(--edge); text-align:left; }
  .price-card .num{ font-size:2.8rem; font-weight:800; letter-spacing:-.03em; }
  .price-card .per{ color:var(--ink-soft); font-weight:600; margin-left:6px; }
  .price-card p{ color:var(--ink-soft); font-size:.92rem; margin:8px 0 20px; }
  .price-card .btn{ width:100%; }
  @media (max-width:860px){ .starter{ grid-template-columns:1fr; } }
  @media (max-width:520px){ .starter .ticks{ grid-template-columns:1fr; } }

  /* featured work */
  .feats{ display:grid; grid-template-columns:repeat(3,1fr); gap:18px; }
  .feat{ display:flex; flex-direction:column; overflow:hidden; }
  .feat .body{ padding:22px 24px 24px; display:flex; flex-direction:column; gap:10px; flex:1; }
  .tag{ font-size:.7rem; font-weight:800; letter-spacing:.08em; text-transform:uppercase; color:var(--accent); }
  .feat h3{ font-size:1.35rem; }
  .award{ display:flex; gap:8px; align-items:flex-start; font-size:.82rem; font-weight:600; color:var(--gold); }
  .award svg{ flex-shrink:0; margin-top:2px; }
  .feat .ticks{ margin:6px 0 8px; }
  .link{ margin-top:auto; display:inline-flex; align-items:center; gap:6px; font-weight:700; font-size:.92rem; text-decoration:none; color:var(--accent); position:relative; z-index:2; }
  @media (hover:hover){ .link:hover{ color:#93c5fd; } }
  @media (max-width:900px){ .feats{ grid-template-columns:1fr; } }

  /* screenshots */
  .shot{ position:relative; aspect-ratio:16/10; overflow:hidden; border-bottom:1px solid var(--edge-soft); background:#0b1733; }
  .shot img{ width:100%; height:100%; object-fit:cover; object-position:top; transition:transform .7s cubic-bezier(.2,.8,.2,1), filter .4s; }
  .shot::after{ content:""; position:absolute; inset:0; background:linear-gradient(180deg,transparent 55%,rgba(7,15,36,.55)); pointer-events:none; }
  .shot.ph{ display:grid; place-items:center; background:
      radial-gradient(120% 90% at 20% 10%,rgba(96,165,250,.35),transparent 60%),
      radial-gradient(90% 80% at 90% 100%,rgba(14,165,233,.25),transparent 60%),
      linear-gradient(135deg,#0f2150,#0b1733); }
  .shot.ph::before{ content:""; position:absolute; inset:0; background-image:linear-gradient(rgba(255,255,255,.05) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.05) 1px,transparent 1px); background-size:28px 28px; mask-image:radial-gradient(circle at center,#000 30%,transparent 75%); -webkit-mask-image:radial-gradient(circle at center,#000 30%,transparent 75%); }
  .ph-ic{ position:relative; width:84px; height:84px; border-radius:24px; display:grid; place-items:center; color:#bfdbfe; background:rgba(255,255,255,.08); border:1px solid rgba(255,255,255,.18); backdrop-filter:blur(8px); -webkit-backdrop-filter:blur(8px); transition:transform .6s cubic-bezier(.2,.8,.2,1); }

  /* tilt + glare */
  .tilt{ position:relative; transform:perspective(900px) rotateX(var(--rx,0deg)) rotateY(var(--ry,0deg)) translateY(var(--ty,0px)); transition:transform .5s cubic-bezier(.2,.8,.2,1), border-color .3s, box-shadow .3s; will-change:transform; }
  .tilt.hovering{ transition:transform .08s linear, border-color .3s, box-shadow .3s; }
  .glare{ position:absolute; inset:0; border-radius:inherit; pointer-events:none; opacity:0; transition:opacity .35s; z-index:1;
    background:radial-gradient(420px circle at var(--mx,50%) var(--my,50%),rgba(255,255,255,.16),transparent 45%); }
  @media (hover:hover){
    .tilt:hover{ --ty:-4px; border-color:rgba(147,197,253,.5); box-shadow:inset 0 1px 0 rgba(255,255,255,.12), 0 30px 60px -28px rgba(37,99,235,.65); }
    .tilt:hover .glare{ opacity:1; }
    .tilt:hover .shot img{ transform:scale(1.06); }
    .tilt:hover .ph-ic{ transform:scale(1.08) rotate(-4deg); }
  }

  /* all projects */
  .filters{ display:flex; flex-wrap:wrap; gap:8px; margin:clamp(40px,6vw,60px) 0 20px; }
  .filters button{ font:inherit; font-size:.88rem; font-weight:600; padding:9px 16px; border-radius:999px; cursor:pointer; color:var(--ink-soft); background:rgba(255,255,255,.04); border:1px solid var(--edge-soft); transition:all .2s; }
  .filters button[aria-pressed="true"]{ color:#fff; background:rgba(59,130,246,.3); border-color:rgba(96,165,250,.6); box-shadow:0 8px 24px -12px rgba(59,130,246,.9); }
  @media (hover:hover){ .filters button:hover{ color:var(--ink); border-color:var(--edge); } }
  .filters .count{ opacity:.6; margin-left:4px; font-weight:500; }
  .projects{ display:grid; grid-template-columns:repeat(3,1fr); gap:18px; }
  .proj{ display:flex; flex-direction:column; overflow:hidden; text-decoration:none; }
  .proj .body{ padding:18px 20px 20px; display:flex; flex-direction:column; gap:7px; flex:1; }
  .proj h3{ font-size:1.1rem; }
  .proj p{ font-size:.9rem; color:var(--ink-soft); line-height:1.5; }
  .proj .sub{ margin-top:auto; padding-top:8px; display:inline-flex; align-items:center; gap:6px; font-size:.8rem; font-weight:600; color:var(--ink-faint); word-break:break-word; transition:color .2s; }
  @media (hover:hover){ a.proj:hover .sub{ color:var(--accent); } }
  .proj .pill{ position:absolute; top:12px; right:12px; z-index:2; font-size:.64rem; font-weight:800; letter-spacing:.06em; text-transform:uppercase; padding:5px 10px; border-radius:999px; color:#fff; background:rgba(7,15,36,.55); border:1px solid rgba(255,255,255,.22); backdrop-filter:blur(10px); -webkit-backdrop-filter:blur(10px); }
  .proj.is-hidden{ display:none; }
  .pop{ animation:pop .55s cubic-bezier(.2,.8,.2,1) both; animation-delay:var(--d,0ms); }
  @keyframes pop{ from{ opacity:0; transform:perspective(900px) translateY(18px) scale(.97); } to{ opacity:1; transform:perspective(900px) translateY(0) scale(1); } }
  .more{ display:flex; justify-content:center; margin-top:26px; }
  .more[hidden]{ display:none; }
  @media (max-width:980px){ .projects{ grid-template-columns:1fr 1fr; } }
  @media (max-width:600px){ .projects{ grid-template-columns:1fr; } }

  /* why + contact */
  .whys{ display:grid; grid-template-columns:repeat(3,1fr); gap:16px; }
  .why{ padding:24px; display:flex; gap:16px; align-items:flex-start; }
  .why h3{ font-size:1.02rem; }
  .why p{ font-size:.9rem; color:var(--ink-soft); margin-top:6px; }
  @media (max-width:900px){ .whys{ grid-template-columns:1fr; } }
  .contact{ display:grid; grid-template-columns:1.3fr 1fr; gap:clamp(24px,4vw,48px); align-items:center; padding:clamp(28px,5vw,52px); position:relative; overflow:hidden; }
  .contact::before{ content:""; position:absolute; width:420px; height:420px; left:-140px; bottom:-200px; border-radius:50%; background:#2563eb; filter:blur(110px); opacity:.4; z-index:-1; }
  .contact h2{ font-size:clamp(1.7rem,3.4vw,2.4rem); margin-top:10px; }
  .contact .muted{ margin-top:12px; }
  .contact-list{ list-style:none; padding:0; margin:0; display:grid; gap:10px; }
  .contact-list a{ display:flex; align-items:center; gap:14px; padding:14px 16px; border-radius:16px; text-decoration:none; background:rgba(255,255,255,.05); border:1px solid var(--edge-soft); transition:border-color .15s, background .15s; }
  .contact-list a .ic{ width:38px; height:38px; border-radius:10px; display:grid; place-items:center; background:rgba(34,197,94,.14); color:#4ade80; border:1px solid rgba(74,222,128,.25); flex-shrink:0; }
  .contact-list b{ display:block; }
  .contact-list span{ display:block; font-size:.82rem; color:var(--ink-soft); }
  @media (hover:hover){ .contact-list a:hover{ border-color:var(--edge); background:rgba(255,255,255,.08); } }
  @media (max-width:860px){ .contact{ grid-template-columns:1fr; } }

  footer{ padding:clamp(48px,7vw,80px) 0 36px; }
  .foot{ display:flex; flex-wrap:wrap; align-items:center; justify-content:space-between; gap:16px; padding-top:24px; border-top:1px solid var(--edge-soft); font-size:.86rem; color:var(--ink-faint); }
  .foot-brand{ display:flex; flex-direction:column; align-items:flex-start; gap:12px; }
  .foot-brand img{ height:34px; width:auto; max-width:none; }
  .foot nav{ display:flex; gap:18px; }
  .foot a{ text-decoration:none; color:var(--ink-soft); }
  @media (hover:hover){ .foot a:hover{ color:var(--ink); } }

  .reveal{ opacity:0; transform:translateY(14px); transition:opacity .6s ease, transform .6s ease; }
  .reveal.in{ opacity:1; transform:none; }
  @media (prefers-reduced-motion:reduce){ html{ scroll-behavior:auto; } *{ transition:none !important; animation:none !important; } .reveal{ opacity:1; transform:none; } }
  @supports not ((backdrop-filter:blur(1px)) or (-webkit-backdrop-filter:blur(1px))){ .glass{ background:rgba(16,30,66,.92); } }
"""

NAV = [("#services","Services"),("#work","Our work"),("#starter","Pricing"),("#contact","Contact")]

def build():
    nav = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)
    services = "\n".join(service_card(*s) for s in SERVICES)
    segs = "\n".join(f'      <div class="seg"><span class="ic">{icon(i)}</span><h3>{n}</h3><p>{d}</p></div>' for i, n, d in SEGMENTS)
    starter = "".join(f"<li>{CHECK}{s}</li>" for s in STARTER)
    feats = "\n".join(featured(*f) for f in FEATURED)
    counts = {k: sum(1 for p in P if p[0] == k) for k, _ in FILTERS}
    counts["all"] = len(P)
    filters = "".join(f'<button type="button" data-f="{k}" aria-pressed="{"true" if k=="all" else "false"}">{t}<span class="count">{counts[k]}</span></button>' for k, t in FILTERS)
    projects = "\n".join(project(*p) for p in P)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Kuvaka Tech: Building Smarter Digital Solutions for Africa</title>
<meta name="description" content="Kuvaka Tech builds smarter digital solutions for African businesses, schools, homes, farms and NGOs, covering connectivity, cybersecurity, websites &amp; software, AI automation, and smart technology." />
<meta name="theme-color" content="#0d1b3d" />
<meta property="og:title" content="Kuvaka Tech" />
<meta property="og:description" content="Websites, apps, AI automation, cybersecurity, smart technology and connectivity for businesses, schools, homes, farms and NGOs." />
<meta property="og:image" content="https://kuvaka.tech/logo-full-dark.png" />
<link rel="icon" href="favicon-48.png" type="image/png" sizes="48x48" />
<link rel="icon" href="favicon.png" type="image/png" sizes="512x512" />
<link rel="apple-touch-icon" href="apple-touch-icon.png" />
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
<div class="glows" aria-hidden="true"><span class="g1"></span><span class="g2"></span><span class="g3"></span></div>

<header class="site-header wrap">
  <div class="glass bar">
    <a class="logo" href="#top" aria-label="Kuvaka Tech Pvt Ltd, home"><img src="logo-header.png" alt="Kuvaka Tech Pvt Ltd" width="557" height="104" /></a>
    <ul class="nav">{nav}</ul>
    <div class="bar-actions">
      <a class="btn btn-primary btn-sm" href="{WA1}" target="_blank" rel="noopener">Talk to Kuvaka</a>
      <button class="menu-btn" id="menu-btn" type="button" aria-expanded="false" aria-controls="mobile-nav" aria-label="Menu">
        <svg class="m" width="20" height="20" viewBox="0 0 24 24" fill="none"><path d="M4 7h16M4 12h16M4 17h16" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>
        <svg class="x" width="20" height="20" viewBox="0 0 24 24" fill="none"><path d="M6 6l12 12M18 6L6 18" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>
      </button>
    </div>
  </div>
  <ul class="glass mobile-nav" id="mobile-nav">{nav}<li><a href="{WA1}" target="_blank" rel="noopener">Talk to Kuvaka on WhatsApp</a></li></ul>
</header>

<main id="top">
  <section class="hero wrap">
    <div class="hero-grid">
      <div>
        <p class="eyebrow">Technology solutions for Africa</p>
        <h1>We build technology <span class="soft">that moves Africa forward.</span></h1>
        <p class="lede muted">Websites, apps, AI automation, cybersecurity, smart technology and connectivity for businesses, schools, homes, farms and NGOs.</p>
        <div class="hero-cta">
          <a class="btn btn-primary" href="{WA1}" target="_blank" rel="noopener">{WA_ICON}Talk to Kuvaka</a>
          <a class="btn btn-glass" href="#work">See our work</a>
        </div>
      </div>
      <div class="glass stats spot">
        <div class="stat"><span class="ic">{icon("layers")}</span><div><b>{built} projects built</b><span>Apps, business systems and websites</span></div></div>
        <div class="stat"><span class="ic">{icon("award")}</span><div><b>Award-winning</b><span>Pekugara, Zimbabwe ICT Excellence Awards 2026</span></div></div>
        <div class="stat"><span class="ic">{icon("star")}</span><div><b>5 divisions, one partner</b><span>From Wi-Fi to custom software</span></div></div>
        <div class="stat"><span class="ic">{icon("globe")}</span><div><b>Zimbabwe and the US</b><span>Clients on both sides of the Atlantic</span></div></div>
      </div>
    </div>
  </section>

  <section class="wrap" id="services">
    <div class="head reveal">
      <p class="eyebrow">What we do</p>
      <h2>Five divisions, one team</h2>
      <p class="muted">Pick what you need. Prices are a starting point and are confirmed after a short call.</p>
    </div>
    <div class="services">
{services}
    </div>
  </section>

  <section class="wrap">
    <div class="head reveal">
      <p class="eyebrow">Who we work with</p>
      <h2>Built for businesses, schools, homes, farms and NGOs</h2>
    </div>
    <div class="glass segs spot reveal">
{segs}
    </div>
  </section>

  <section class="wrap" id="starter">
    <div class="glass starter spot reveal">
      <div>
        <p class="eyebrow">Kuvaka Business Starter</p>
        <h2>One monthly plan. Your whole digital foundation.</h2>
        <p class="muted">A single setup fee plus a simple monthly subscription gets a small business online, protected and supported.</p>
        <ul class="ticks">{starter}</ul>
      </div>
      <div class="price-card">
        <div><span class="num">$250</span><span class="per">setup</span></div>
        <p>+ $40/month ongoing. Indicative pricing, confirmed after a short call.</p>
        <a class="btn btn-primary" href="{WA1}" target="_blank" rel="noopener">Ask about Business Starter</a>
      </div>
    </div>
  </section>

  <section class="wrap" id="work">
    <div class="head reveal">
      <p class="eyebrow">Our work</p>
      <h2>Projects &amp; platforms we've built</h2>
      <p class="muted">Applications, business systems and websites built and maintained by Kuvaka Tech, plus what we're building next.</p>
    </div>
    <div class="feats">
{feats}
    </div>
    <div class="filters" role="group" aria-label="Filter projects">{filters}</div>
    <div class="projects" id="projects">
{projects}
    </div>
    <div class="more" id="more"><button class="btn btn-glass" type="button" id="more-btn">Show all {len(P)} projects</button></div>
  </section>

  <section class="wrap">
    <div class="whys">
      <div class="glass why spot reveal"><span class="ic">{icon("layers")}</span><div><h3>One partner, five divisions</h3><p>Connectivity, security, software, AI and smart devices, coordinated in one place.</p></div></div>
      <div class="glass why spot reveal"><span class="ic">{icon("star")}</span><div><h3>Honest pricing</h3><p>Genuine hardware, no inflated markups, no disappearing after the sale.</p></div></div>
      <div class="glass why spot reveal"><span class="ic">{icon("headset")}</span><div><h3>Real support</h3><p>Before, during and after your project, on WhatsApp, not a ticket queue.</p></div></div>
    </div>
  </section>

  <section class="wrap" id="contact">
    <div class="glass contact spot reveal">
      <div>
        <p class="eyebrow">Talk to Kuvaka</p>
        <h2>Ready to build something smarter?</h2>
        <p class="muted">Tell us what you're working with: connectivity, security, a website, automation or all of it, and we'll help you figure out where to start. We serve clients nationwide.</p>
      </div>
      <ul class="contact-list">
        <li><a href="{WA1}" target="_blank" rel="noopener"><span class="ic">{WA_ICON}</span><div><b>+1 203 503 4159</b><span>WhatsApp</span></div></a></li>
        <li><a href="{WA2}" target="_blank" rel="noopener"><span class="ic">{WA_ICON}</span><div><b>+263 77 532 7671</b><span>WhatsApp, Zimbabwe</span></div></a></li>
      </ul>
    </div>
  </section>
</main>

<footer class="wrap">
  <div class="foot">
    <div class="foot-brand"><img src="logo-header.png" alt="Kuvaka Tech Pvt Ltd" width="557" height="104" loading="lazy" /><span>&copy; 2026 Kuvaka Tech Pvt Ltd. Building smarter digital solutions for Africa.</span></div>
    <nav><a href="privacy-policy.html">Privacy Policy</a><a href="terms-and-conditions.html">Terms &amp; Conditions</a></nav>
  </div>
</footer>

<script>
(function(){{
  var btn = document.getElementById('menu-btn'), nav = document.getElementById('mobile-nav');
  function close(){{ btn.setAttribute('aria-expanded','false'); nav.classList.remove('open'); }}
  btn.addEventListener('click', function(){{
    var open = btn.getAttribute('aria-expanded') === 'true';
    btn.setAttribute('aria-expanded', String(!open)); nav.classList.toggle('open', !open);
  }});
  nav.querySelectorAll('a').forEach(function(a){{ a.addEventListener('click', close); }});
  window.addEventListener('resize', function(){{ if (window.innerWidth > 860) close(); }});

  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var buttons = document.querySelectorAll('.filters button');
  var cards = Array.prototype.slice.call(document.querySelectorAll('#projects .proj'));
  var more = document.getElementById('more'), moreBtn = document.getElementById('more-btn');
  var LIMIT = 9, current = 'all', expanded = false;
  function render(animate){{
    var shown = 0;
    cards.forEach(function(c){{
      var match = current === 'all' || c.getAttribute('data-g') === current;
      var visible = match && (current !== 'all' || expanded || shown < LIMIT);
      if (match) shown++;
      c.classList.toggle('is-hidden', !visible);
      c.classList.remove('pop');
    }});
    more.hidden = !(current === 'all' && !expanded && cards.length > LIMIT);
    if (animate && !reduce){{
      var i = 0;
      cards.forEach(function(c){{
        if (c.classList.contains('is-hidden')) return;
        void c.offsetWidth;
        c.style.setProperty('--d', Math.min(i++, 12) * 45 + 'ms');
        c.classList.add('pop');
      }});
    }}
  }}
  buttons.forEach(function(b){{
    b.addEventListener('click', function(){{
      current = b.getAttribute('data-f');
      buttons.forEach(function(x){{ x.setAttribute('aria-pressed', String(x === b)); }});
      render(true);
    }});
  }});
  moreBtn.addEventListener('click', function(){{ expanded = true; render(true); }});
  render(false);

  // reveal project cards as they scroll in, one after another
  if ('IntersectionObserver' in window && !reduce){{
    var cio = new IntersectionObserver(function(entries){{
      var k = 0;
      entries.forEach(function(e){{
        if (!e.isIntersecting) return;
        e.target.style.setProperty('--d', (k++ * 80) + 'ms');
        e.target.classList.add('pop');
        cio.unobserve(e.target);
      }});
    }}, {{ rootMargin: '0px 0px -6% 0px' }});
    document.querySelectorAll('.feat, #projects .proj').forEach(function(c){{ c.style.opacity = 0; cio.observe(c); c.addEventListener('animationend', function(){{ c.style.opacity = ''; }}, {{ once: true }}); }});
    // keep cards revealed by filtering visible
    buttons.forEach(function(b){{ b.addEventListener('click', function(){{ cards.forEach(function(c){{ c.style.opacity = ''; cio.unobserve(c); }}); }}); }});
    moreBtn.addEventListener('click', function(){{ cards.forEach(function(c){{ c.style.opacity = ''; cio.unobserve(c); }}); }});
  }}

  // 3D tilt, glare and spotlight that follow the cursor
  if (window.matchMedia('(hover: hover) and (pointer: fine)').matches && !reduce){{
    document.querySelectorAll('.tilt').forEach(function(el){{
      el.addEventListener('pointermove', function(e){{
        var r = el.getBoundingClientRect(), x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
        el.classList.add('hovering');
        el.style.setProperty('--rx', ((0.5 - y) * 8).toFixed(2) + 'deg');
        el.style.setProperty('--ry', ((x - 0.5) * 10).toFixed(2) + 'deg');
        el.style.setProperty('--mx', (x * 100) + '%');
        el.style.setProperty('--my', (y * 100) + '%');
      }});
      el.addEventListener('pointerleave', function(){{
        el.classList.remove('hovering');
        el.style.setProperty('--rx', '0deg'); el.style.setProperty('--ry', '0deg');
      }});
    }});
    document.querySelectorAll('.spot').forEach(function(el){{
      el.addEventListener('pointermove', function(e){{
        var r = el.getBoundingClientRect();
        el.style.setProperty('--mx', (e.clientX - r.left) + 'px');
        el.style.setProperty('--my', (e.clientY - r.top) + 'px');
      }});
    }});
  }}

  var els = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window){{
    var io = new IntersectionObserver(function(entries){{
      entries.forEach(function(e){{ if (e.isIntersecting){{ e.target.classList.add('in'); io.unobserve(e.target); }} }});
    }}, {{ rootMargin: '0px 0px -8% 0px' }});
    els.forEach(function(el){{ io.observe(el); }});
  }} else {{ els.forEach(function(el){{ el.classList.add('in'); }}); }}
}})();
</script>
</body>
</html>
"""

open(sys.argv[1], "w", encoding="utf-8", newline="\n").write(build())
print("built", built, "soon", soon)
