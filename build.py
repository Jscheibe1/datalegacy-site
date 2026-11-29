#!/usr/bin/env python3
# DataLegacy production site builder — brand system per project file 67.
import os, html

OUT = "/home/claude/datalegacy-site"
DOMAIN = "https://datalegacy.io"   # [CONFIRM] production domain
EMAIL = "info@datalegacy.io"
FORMSPREE = "https://formspree.io/f/YOUR_FORM_ID"  # TODO: replace with real Formspree ID(s)

MARK = '<svg class="mark" viewBox="0 0 64 64" width="34" height="34" role="img" aria-label="DataLegacy"><rect width="64" height="64" fill="#1C3A2D"/><rect x="16" y="13" width="32" height="5" fill="#F3F4ED"/><rect x="16" y="24" width="22" height="5" fill="#F3F4ED"/><rect x="16" y="35" width="28" height="5" fill="#A9894B"/><rect x="16" y="46" width="14" height="5" fill="#F3F4ED"/></svg>'
MARK_REV = '<svg class="mark" viewBox="0 0 64 64" width="34" height="34" role="img" aria-label="DataLegacy"><rect width="64" height="64" fill="#F3F4ED"/><rect x="16" y="13" width="32" height="5" fill="#12261D"/><rect x="16" y="24" width="22" height="5" fill="#12261D"/><rect x="16" y="35" width="28" height="5" fill="#A9894B"/><rect x="16" y="46" width="14" height="5" fill="#12261D"/></svg>'

FAVICON = "data:image/svg+xml," + html.escape('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#1C3A2D"/><rect x="16" y="13" width="32" height="5" fill="#F3F4ED"/><rect x="16" y="24" width="22" height="5" fill="#F3F4ED"/><rect x="16" y="35" width="28" height="5" fill="#A9894B"/><rect x="16" y="46" width="14" height="5" fill="#F3F4ED"/></svg>').replace('"','%22').replace('#','%23')

PAGES = {}  # slug -> dict(title, desc, main, schema, clean)

HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>__TITLE__</title>
<meta name="description" content="__DESC__">
<link rel="canonical" href="__CANON__">
<meta property="og:type" content="website">
<meta property="og:site_name" content="DataLegacy">
<meta property="og:title" content="__TITLE__">
<meta property="og:description" content="__DESC__">
<meta property="og:url" content="__CANON__">
<meta property="og:image" content="https://datalegacy.io/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://datalegacy.io/og.png">
__ROBOTS__
<link rel="icon" href="__FAVICON__">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Besley:wght@500;600;700&family=Wix+Madefor+Text:wght@400;500;600;700&family=Spline+Sans+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/site.css">
<!-- ======================================================================
  ANALYTICS — paste tags here before launch (ad partner):
  1) Google tag (gtag.js) for GA4 + Google Ads
  2) Meta Pixel
  Conversion events fire on /thank-you.html (see that page) and on
  form submit via js/site.js (dl_lead event hook).
======================================================================= -->
__SCHEMA__
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
  <a class="brand" href="index.html">__MARK__<span class="wordmark">DataLegacy</span></a>
  <nav class="nav" aria-label="Main">
    <a href="how-it-works.html">How It Works</a>
    <a href="faq.html">FAQ</a>
    <a href="apply.html">Apply</a>
    <a href="contact.html">Contact</a>
    <a class="btn btn-solid" href="request-a-call.html">Request a Call</a>
    <button class="navclose" aria-label="Close menu">Close &#10005;</button>
  </nav>
  <button class="navtoggle" aria-label="Menu" aria-expanded="false">Menu</button>
</header>
<main id="main">
"""

FOOT = """</main>
<footer class="site-foot">
  <div class="wrap">
    <a class="brand" href="index.html">__MARKREV__<span class="wordmark">DataLegacy</span></a>
    <nav class="fnav" aria-label="Footer">
      <a href="how-it-works.html">How It Works</a>
      <a href="how-it-works.html#privacy">Privacy &amp; Control</a>
      <a href="index.html#fees">Fees</a>
      <a href="index.html#about">About</a>
      <a href="faq.html">FAQ</a>
      <a href="apply.html">Apply</a>
      <a href="contact.html">Contact</a>
    </nav>
    <nav class="fnav flegal" aria-label="Legal"><a href="terms.html">Terms of Service</a><a href="privacy.html">Privacy Policy</a><a href="accessibility.html">Accessibility</a></nav>
    <p class="mono small"><a href="mailto:__EMAIL__">__EMAIL__</a> &middot; datalegacy.io</p>
    <p class="small">DataLegacy is not a law firm and does not provide legal, tax or investment advice. Please consult your own attorney and CPA. Indicative figures are not a quote or a guarantee of any outcome. &copy; 2026 DataLegacy. All rights reserved.</p>
  </div>
</footer>
<div class="mobilecta"><a class="btn btn-gold" href="request-a-call.html">Request a Confidential Call</a><span class="mono tiny">Confidential. No obligation.</span></div>
<script src="js/site.js" defer></script>
</body>
</html>
"""

def sec(label, h, body, cls=""):
    return f'<section class="sec {cls}"><div class="wrap"><p class="eyebrow mono">{label}</p><h2>{h}</h2>{body}</div></section>'

# ---------------------------------------------------------------- RECORD PANEL (hero)
RECORD = """
<div class="record" id="recanim" aria-label="Illustrative anonymized record"><span class="scan" aria-hidden="true"></span>
  <div class="rhead mono"><span>RAW RECORD <b>(ILLUSTRATIVE)</b></span><span class="rstate" data-state>SOURCE</span></div>
  <div class="rbody mono">
    <div class="rline" data-pii><span class="k">CUSTOMER</span><span class="v">Harold W. Jensen</span></div>
    <div class="rline" data-pii><span class="k">DRIVER</span><span class="v">M. Alvarez &middot; #0441</span></div>
    <div class="rline"><span class="k">ROUTE</span><span class="v">REGIONAL&ndash;SOUTHWEST</span></div>
    <div class="rline"><span class="k">DURATION</span><span class="v">6.2 HRS</span></div>
    <div class="rline"><span class="k">OUTCOME</span><span class="v">DELIVERED &middot; ON TIME</span></div>
  </div>
  <p class="mono tiny rnote">Names and identifiers are stripped. The operational signal stays.</p>
</div>"""

# ---------------------------------------------------------------- HOME
value_rows = [
 ("Email &amp; chat","Vendor threads, client conversations, project discussions"),
 ("Procedures","Manuals, process documents, operating protocols"),
 ("CRM &amp; pipeline","Deal history, client notes, wins and losses"),
 ("Support tickets","Real problems, troubleshooting, resolutions"),
 ("Financial records","Invoices, quote changes, ledger notes"),
 ("Project histories","Milestones, revisions, scope changes"),
 ("Training materials","Onboarding decks, scripts, evaluation guides"),
 ("Decision records","Why choices were made, and what happened"),
]
value_tbl = "".join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a,b in value_rows)

quals = [
 ("1","20 or more full-time employees","Ideally 30 to 200 in desk or administrative roles. Present or peak headcount both count."),
 ("2","Three or more years in operation","Ideally 8 to 15 years or more, with records still accessible in your systems."),
 ("3","Digital systems","CRM, ERP, project management, email or accounting software holding thousands of records."),
 ("4","Based in the U.S., UK or Canada","Mainly English-language business communication."),
 ("5","Clear rights to your records","Your company owns its internal records, and client contracts don't forbid this use."),
]
qual_html = "".join(f'<div class="qrow"><span class="qnum mono">{n}</span><div><h3>{t}</h3><p>{d}</p></div></div>' for n,t,d in quals)

fit_items = ["20 or more employees","3 or more years in operation","Digital systems holding your records","Based in the U.S., UK or Canada","Clear rights to your records"]
fit_html = "".join(f'<label class="fitrow"><input type="checkbox" class="fit"><span class="tog" aria-hidden="true"></span><span>{x}</span></label>' for x in fit_items)

value_shape = [
 ("Team size","Desk employees, present or at peak"),
 ("Years of records","How far back your digital history goes"),
 ("Connected systems","Records that trace a full workflow across tools"),
 ("Documented outcomes","Resolved tickets, closed deals, finished projects"),
 ("Exclusivity","Exclusive licenses usually command a higher price"),
]
shape_tbl = "".join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a,b in value_shape)

HOME = f"""
<section class="hero">
  <div class="wrap herogrid">
    <div>
      <p class="eyebrow mono">We represent the owner, never the buyer</p>
      <h1 class="herohead">You spent decades building records. <span class="hlb">AI labs will pay for them.</span></h1>
      <p class="lede herosub">CRM, email and project history can become a six-figure license. DataLegacy represents you &mdash; anonymized, controlled, and approved by you at every step.</p>
      <div class="ctarow">
        <a class="btn btn-gold" href="request-a-call.html">Request a Confidential Call</a>
        <a class="btn btn-line" href="how-it-works.html">See How It Works</a>
      </div>
      <div class="trustrow mono"><span>Free 30-minute call</span><span>You share no data</span><span>No obligation</span></div>
    </div>
    {RECORD}
  </div>
</section>

{sec("The asset","Years of ordinary work are what make records valuable",
f'''<p class="lead">Records are worth most when they span several years, involve many people, and connect across systems such as Salesforce, HubSpot, Jira, NetSuite, Procore or QuickBooks.</p>
<div class="tscroll"><table class="hairline valtable">{value_tbl}</table></div>
<div class="yearschart" id="yearschart" aria-label="Illustrative chart: record value rises with years of history">
  <div class="ybars"><span class="ybar lite" style="--h:10px"></span><span class="ybar lite" style="--h:16px"></span><span class="ybar" style="--h:26px"></span><span class="ybar" style="--h:36px"></span><span class="ybar" style="--h:46px"></span><span class="ybar" style="--h:56px"></span><span class="ybar" style="--h:66px"></span><span class="ybar" style="--h:76px"></span><span class="ybar" style="--h:86px"></span><span class="ybar" style="--h:96px"></span><span class="ybar" style="--h:106px"></span><span class="ybar" style="--h:116px"></span><span class="ybar" style="--h:124px"></span><span class="ybar" style="--h:132px"></span><span class="ybar" style="--h:140px"></span><span class="ybar" style="--h:148px"></span><span class="ybar" style="--h:156px"></span><span class="ybar" style="--h:164px"></span></div>
  <div class="ylabels mono"><span>3+ years</span><span>8 to 15 years: ideal</span><span>15+</span></div>
</div>
<p class="mono tiny">Illustrative timeline. Key value drivers: 3+ to 15+ years of digital history, many contributors, connected systems, documented outcomes.</p>''')}

{sec("Qualification","Who qualifies",
f'''<div class="quals">{qual_html}</div>
<div class="twocol">
<div><h3 class="mono eyebrow">Also a strong fit</h3><p>Owners nearing retirement, companies preparing for a sale, and closed firms that still hold their archives. Specialized accounting, legal, financial and engineering firms can qualify with as few as 10 to 15 professionals.</p></div>
<div><h3 class="mono eyebrow">Usually not a fit</h3><p>Fewer than 10 staff, paper-only records, or records held by an outside vendor.</p></div>
</div>
<h3 class="mono eyebrow">Industries we focus on</h3>
<p>Accounting and financial services, software, contact centers, logistics, field services, construction and engineering, consulting, legal, and retail.</p>
<div class="fitbox">
  <h3>Check your fit</h3>
  <p class="mono tiny">Illustrative. Nothing you select here is sent or stored.</p>
  {fit_html}
  <p class="fitverdict" data-fitverdict>Toggle what applies to you.</p>
  <a class="btn btn-gold" href="apply.html">Apply Now</a>
</div>''')}

<section class="sec dark" id="fees"><div class="wrap">
  <p class="eyebrow mono">Fees</p>
  <div class="bignum"><span class="num serif">$0</span><span class="mono eyebrow">Upfront cost</span></div>
  <h2>We're paid only when you are</h2>
  <p class="lead">No retainer, no consulting fee, no evaluation charge. Our success fee is agreed in writing before anything is shared with buyers, and it's paid only from a closed license. If you decline every offer, you owe nothing.</p>
  <h3 class="mono eyebrow">What shapes the value of a license</h3>
  <div class="tscroll"><table class="hairline valtable">{shape_tbl}</table></div>
  <p>Indicative valuations typically start at six figures. Final offers are determined by lab demand. Some companies receive no offer, and DataLegacy does not guarantee any outcome.</p>
  <p>For reference, enterprise data licenses have ranged from $100K to over $3M, and one buyer, <a href="https://www.micro1.ai/company-data" rel="noopener" target="_blank">micro1</a>, has publicly committed $1&nbsp;billion to licensing enterprise operational data over the next 12 months.</p>
</div></section>

<section class="sec" id="about"><div class="wrap">
  <p class="eyebrow mono">About</p>
  <h2>Who you'll work with</h2>
  <blockquote class="pull serif">&ldquo;The business owner keeps ownership, approval and control of their data at every step.&rdquo;</blockquote>
  <p>DataLegacy was founded by Justin Lubert and Joshua Scheibe &mdash; a combined 15+ years of high-value sales, advisory and business development work across AI infrastructure, private equity, private aviation and strategic partnerships.</p>
  <p>They built the firm around the single rule quoted above: the owner stays in control at every step, or the deal doesn't happen.</p>
  <p>Your first call is with one of the founders, and the founders stay directly involved from first conversation to final payout &mdash; you are never handed off to a junior team.</p>
  <div class="founders">
    <div class="fcard"><span class="serif fname">Justin Lubert</span><span class="mono eyebrow">Co-founder</span><p>A decade of high-value sales and advisory work across AI infrastructure, private aviation and private equity, guiding founders and owners through complex, high-stakes transactions.</p></div>
    <div class="fcard"><span class="serif fname">Joshua Scheibe</span><span class="mono eyebrow">Co-founder</span><p>Founder of a Los Angeles advisory practice, with years of capital, private equity and business development work across consumer, entertainment and technology.</p></div>
  </div>
  <div class="ctarow"><a class="btn btn-solid" href="request-a-call.html">Request a Call</a><a class="btn btn-line" href="how-it-works.html">How It Works</a></div>
</div></section>
"""

# ---------------------------------------------------------------- HOW IT WORKS
steps = [
 ("1","Introductory call","Thirty minutes on your systems, your history and what you'd be open to. You share no data."),
 ("2","Engagement agreement","No upfront fee. Our success fee is fixed in writing here, before anything goes to a buyer."),
 ("3","System manifest","About 30 to 40 minutes with us to list your tools and record volumes. No records are involved."),
 ("4","Buyer review and offers","Established AI data companies that supply leading labs review your anonymized profile and make written offers."),
 ("5","You decide","You see each buyer's name, scope, exclusivity, price and privacy terms. Approve one, or walk away at no cost."),
 ("6","License and payout","Your team sends the approved records directly to the buyer you chose, who pays you on the terms you signed."),
]
steps_html = "".join(f'<li class="step"><span class="qnum mono">{n}</span><div><h3>{t}</h3><p>{d}</p></div></li>' for n,t,d in steps)

faqs = [
 ("Is this legitimate?","Yes. AI labs are publicly spending on enterprise operational data; one buyer, micro1, announced a $1 billion commitment over 12 months, financed by Citi and Hercules Capital. DataLegacy is an advisory firm that represents business owners in those transactions. The first call is free, confidential, and you share no data."),
 ("Will my employees' or customers' information be exposed?","No. Regulated compliance data such as PHI and PCI is stripped before transmission. Buyers anonymize personal information under enforceable contracts and are bound by covenants forbidding re-identification. We ask each buyer to show you their method and a sample before you approve anything."),
 ("My client contracts have confidentiality clauses. Is that a problem?","No. Where a client contract limits how its records can be used, that client's records are left out of the manifest entirely. We recommend your attorney review every agreement."),
 ("Who are the buyers?","Established AI data companies that supply leading labs. You see each buyer's name, scope, exclusivity, price and privacy terms in writing before you approve anything, and your identity is shared only after you approve."),
 ("Do I give up ownership of my records?","No. You keep your original records. A license defines how the buyer may use them. Licenses are often exclusive for AI training, and some buyers own the anonymized copy they produce; we explain those terms in plain language before you sign."),
 ("What does it cost?","Nothing upfront. No retainer, consulting fee or evaluation charge. Our success fee is agreed in writing before anything is shared with buyers and is paid only from a closed license."),
 ("What if I change my mind?","You can stop at any point before signing, at no cost. If you decline every offer, you owe nothing."),
 ("Should my attorney review this?","Yes, we recommend it on every agreement. DataLegacy is not a law firm and does not provide legal, tax or investment advice."),
 ("What kinds of business records do AI labs license?","Operational history: CRM and pipeline data, email and chat threads, support tickets, project histories, procedures, training materials and financial workflows. Labs use anonymized records of real work to train and evaluate AI agents on how business actually gets done."),
 ("How much could my company's records be worth?","Indicative valuations typically start at six figures, and enterprise data licenses have ranged from $100K to over $3M. Value is driven by team size, years of records, connected systems, documented outcomes and exclusivity. Final offers are set by lab demand, some companies receive no offer, and DataLegacy does not guarantee any outcome."),
 ("Why are AI companies buying business data now?","Public web data is largely exhausted, and labs now need records of real operational work to train AI agents. One buyer, micro1, announced a $1 billion commitment to licensing enterprise operational data over 12 months in October 2026, financed by Citi and Hercules Capital."),
]
faq_html = "".join(f'<details class="faq"><summary>{q}</summary><p>{a}</p></details>' for q,a in faqs)

HOW = f"""
<section class="hero slim"><div class="wrap">
  <p class="eyebrow mono">Process</p>
  <h1>How a license comes together</h1>
  <p class="lede">Six steps from first call to payout. You make every decision; we do the work in between. Illustrative timeline &mdash; most transactions target a close 4 to 6 weeks after the manifest is set.</p>
</div></section>

<section class="sec"><div class="wrap">
  <div class="procmeta mono"><span>Manifest set</span><span>Typical close: 4 to 6 weeks &middot; illustrative</span></div>
  <div class="procbar"><span class="procfill" data-procfill></span></div>
  <div class="procwrap" id="procwrap"><span class="rail" aria-hidden="true"></span><span class="railfill" data-railfill aria-hidden="true"></span>
  <ol class="steps">{steps_html}</ol>
  </div>
</div></section>

<section class="sec dark" id="privacy"><div class="wrap">
  <p class="eyebrow mono">Privacy &amp; control</p>
  <h2>Your data never touches our servers</h2>
  <p class="lead">We work only from a description of your systems. We never hold, store or read your raw business records.</p>
  <div class="flowdiag" aria-label="Illustrative transfer diagram">
    <div class="fbox solid">Your company</div>
    <div class="fbox dashed">DataLegacy<span>Anonymized manifest description only. No records pass through here.</span></div>
    <div class="fbox gold">Lab secure enclave</div>
  </div>
  <p class="mono tiny">Illustrative transfer. Records move directly from your company to the buyer you approve.</p>
  <div class="twocol">
    <div><h3>What you're agreeing to</h3><p>You keep your original records. Licenses are often exclusive for AI training, and some buyers own the anonymized copy they produce. We explain those terms in plain language before you sign.</p></div>
    <div><h3>Your approval, every time</h3><p>You approve every buyer, record category and term. Identity is shared only after you approve.</p></div>
    <div><h3>Privacy protection</h3><p>Regulated compliance data such as PHI and PCI is stripped before transmission. Buyers anonymize personal information under enforceable contracts, and are bound by legal covenants forbidding re-identification. We ask each buyer to show you their method and a sample.</p></div>
    <div><h3>Your contracts are respected</h3><p>Where a client contract limits how its records can be used, that client's records are left out. We recommend your attorney review every agreement.</p></div>
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <p class="eyebrow mono">Representation</p>
  <h2>Why owners use an advisor</h2>
  <p class="lead">You can deal with buyers directly. An advisor helps you approach multiple buyers and compare any offers you receive.</p>
  <div class="twocol">
    <div><h3>More than one buyer</h3><p>One buyer sets one price. Several vetted buyers review your anonymized profile, so you compare written offers side by side.</p></div>
    <div><h3>Terms read for you</h3><p>Exclusivity, ownership of the anonymized copy, privacy handling and payment timing differ by buyer. We flag what matters before you sign.</p></div>
    <div><h3>Less work for your team</h3><p>We prepare the manifest, answer buyer questions and manage the process.</p></div>
    <div><h3>One side only</h3><p>We represent the business owner, never the buyer.</p></div>
  </div>
  <p class="mono tiny">Illustrative example below. No offers, names or amounts shown are real.</p>
  <div class="offers">
    <div class="offer"><div class="ohead"><span class="serif">Lab A</span><span class="tag mono">EXCLUSIVE</span></div><dl class="mono"><div><dt>Buyer</dt><dd><span class="redact" style="width:62%"></span></dd></div><div><dt>Scope</dt><dd><span class="redact" style="width:78%"></span></dd></div><div><dt>Term</dt><dd><span class="redact" style="width:38%"></span></dd></div><div><dt>Offer</dt><dd><span class="redact gold" style="width:50%"></span></dd></div></dl></div>
    <div class="offer"><div class="ohead"><span class="serif">Lab B</span><span class="tag mono gold">NON-EXCLUSIVE</span></div><dl class="mono"><div><dt>Buyer</dt><dd><span class="redact" style="width:55%"></span></dd></div><div><dt>Scope</dt><dd><span class="redact" style="width:64%"></span></dd></div><div><dt>Term</dt><dd><span class="redact" style="width:44%"></span></dd></div><div><dt>Offer</dt><dd><span class="redact gold" style="width:58%"></span></dd></div></dl></div>
  </div>
  <p>Identity is shared only after you approve.</p>
</div></section>

<section class="sec" id="questions"><div class="wrap">
  <p class="eyebrow mono">Questions</p>
  <h2>Questions owners ask</h2>
  <p class="lead">Is it legitimate, will anything be exposed, what does it cost, who are the buyers &mdash; answered in plain words.</p>
  <div class="ctarow"><a class="btn btn-solid" href="faq.html">Read the FAQ</a><a class="btn btn-gold" href="request-a-call.html">Request a Confidential Call</a></div>
</div></section>
"""

# ---------------------------------------------------------------- FORMS
def hidden_utm():
    return ('<input type="hidden" name="utm_source"><input type="hidden" name="utm_medium">'
            '<input type="hidden" name="utm_campaign"><input type="hidden" name="utm_term">'
            '<input type="hidden" name="utm_content"><input type="hidden" name="referrer">'
            '<input type="hidden" name="landing_page">'
            '<input type="text" name="_gotcha" style="display:none" tabindex="-1" autocomplete="off">')

EMP_SEL = '<select name="desk_employees" required><option value="" selected disabled>Select</option><option>Fewer than 10</option><option>10 to 19</option><option>20 to 29</option><option>30 to 200</option><option>More than 200</option></select>'
YRS_SEL = '<select name="years_of_records" required><option value="" selected disabled>Select</option><option>Under 3 years</option><option>3 to 7 years</option><option>8 to 15 years</option><option>15+ years</option></select>'
IND_SEL = '<select name="industry"><option value="" selected disabled>Select</option><option>Accounting / financial services</option><option>Software</option><option>Contact center</option><option>Logistics</option><option>Field services</option><option>Construction / engineering</option><option>Consulting</option><option>Legal</option><option>Retail</option><option>Other</option></select>'

APPLY = f"""
<section class="hero slim"><div class="wrap">
  <p class="eyebrow mono">Apply</p>
  <h1>Find out whether your records qualify</h1>
  <p class="lede">A few questions tell us enough to gauge buyer interest. You won't be asked to share any data, and applying costs nothing.</p>
</div></section>
<section class="sec"><div class="wrap narrow">
  <form class="form card" action="{FORMSPREE}" method="POST" data-dlform data-goal="apply">
    <input type="hidden" name="_subject" value="DataLegacy — New application">
    <input type="hidden" name="form_name" value="apply">
    {hidden_utm()}
    <label>Full name<input type="text" name="name" required autocomplete="name"></label>
    <label>Email<input type="email" name="email" required autocomplete="email"></label>
    <label>Phone <span class="opt">(optional)</span><input type="tel" name="phone" autocomplete="tel"></label>
    <label>Company<input type="text" name="company" required autocomplete="organization"></label>
    <label>Industry{IND_SEL}</label>
    <label>Desk employees{EMP_SEL}</label>
    <label>Years of digital records{YRS_SEL}</label>
    <label>Main systems <span class="opt">(optional)</span><input type="text" name="main_systems" placeholder="e.g. QuickBooks, HubSpot, Procore"></label>
    <label>Who referred you? <span class="opt">(optional)</span><input type="text" name="referred_by" placeholder="A colleague, advisor or partner"></label>
    <label>Anything we should know? <span class="opt">(optional)</span><textarea name="notes" rows="4"></textarea></label>
    <button class="btn btn-solid" type="submit">Submit Application</button>
    <p class="small">Free and confidential. The founders review every application personally and reply by email within one business day. Your details are never shared with buyers without your approval. See our <a href="privacy.html">Privacy Policy</a>.</p>
  </form>
</div></section>
"""

CALL = f"""
<section class="hero slim"><div class="wrap">
  <p class="eyebrow mono">Consultation</p>
  <h1>Request a call</h1>
  <p class="lede">Thirty minutes on your systems, your history and what you'd be open to. You share no data, and there's no obligation.</p>
  <ol class="ministeps mono">
    <li><b>1</b> Choose a day and time that suits you.</li>
    <li><b>2</b> A founder confirms with a calendar invite within one business day.</li>
    <li><b>3</b> After the call, you decide whether to go further.</li>
  </ol>
  <p class="mono tiny">Prefer email? <a href="mailto:{EMAIL}">{EMAIL}</a></p>
</div></section>
<section class="sec"><div class="wrap narrow">
  <form class="form card" action="{FORMSPREE}" method="POST" data-dlform data-goal="call">
    <input type="hidden" name="_subject" value="DataLegacy — Call request">
    <input type="hidden" name="form_name" value="request-a-call">
    {hidden_utm()}
    <label>Full name<input type="text" name="name" required autocomplete="name"></label>
    <label>Email<input type="email" name="email" required autocomplete="email"></label>
    <label>Phone <span class="opt">(optional)</span><input type="tel" name="phone" autocomplete="tel"></label>
    <label>Company<input type="text" name="company" required autocomplete="organization"></label>
    <label>Desk employees{EMP_SEL}</label>
    <label>Years of digital records{YRS_SEL}</label>
    <label>Main systems <span class="opt">(optional)</span><input type="text" name="main_systems" placeholder="e.g. QuickBooks, HubSpot, Procore"></label>
    <fieldset><legend>Preferred time for the 30-minute call</legend>
      <label>Date (Monday to Friday)<input type="date" name="preferred_date"></label>
      <label>Time of day<select name="preferred_time"><option value="" selected disabled>Select</option><option>Morning (8–11 am)</option><option>Midday (11 am–2 pm)</option><option>Afternoon (2–5 pm)</option></select></label>
      <p class="small mono" data-tznote>Times are in your local time zone.</p>
    </fieldset>
    <button class="btn btn-solid" type="submit">Request This Time</button>
    <p class="small">Free and confidential. A founder will confirm by email with a calendar invite. Your details are never shared with buyers without your approval. See our <a href="privacy.html">Privacy Policy</a>.</p>
  </form>
</div></section>
"""

CONTACT = f"""
<section class="hero slim"><div class="wrap">
  <p class="eyebrow mono">Contact</p>
  <h1>Get in touch</h1>
  <p class="lede">Questions about the process, a specific system, or whether your records qualify &mdash; send a note and the founders reply within one business day.</p>
  <p class="mono tiny">Email: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
</div></section>
<section class="sec"><div class="wrap narrow">
  <form class="form card" action="{FORMSPREE}" method="POST" data-dlform data-goal="contact">
    <input type="hidden" name="_subject" value="DataLegacy — Contact message">
    <input type="hidden" name="form_name" value="contact">
    {hidden_utm()}
    <label>Full name<input type="text" name="name" required autocomplete="name"></label>
    <label>Email<input type="email" name="email" required autocomplete="email"></label>
    <label>Company <span class="opt">(optional)</span><input type="text" name="company" autocomplete="organization"></label>
    <label>Message<textarea name="message" rows="6" required></textarea></label>
    <button class="btn btn-solid" type="submit">Send Message</button>
    <p class="small">Confidential. No obligation. See our <a href="privacy.html">Privacy Policy</a>.</p>
  </form>
</div></section>
"""

THANKS = f"""
<section class="hero slim"><div class="wrap">
  <p class="eyebrow mono">Received</p>
  <h1>Thank you &mdash; it's in</h1>
  <p class="lede">The founders review every submission personally and reply by email within one business day, usually with a calendar invite for a 30-minute call.</p>
  <div class="ctarow"><a class="btn btn-line" href="how-it-works.html">Read How It Works</a><a class="btn btn-line" href="index.html">Back to Home</a></div>
  <p class="mono tiny">Need to add something? Email <a href="mailto:{EMAIL}">{EMAIL}</a></p>
</div></section>
<!-- CONVERSION PAGE: fire GA4 / Google Ads / Meta "Lead" events here. js/site.js already calls gtag('event','generate_lead') and fbq('track','Lead') when those tags exist. -->
"""

# ---------------------------------------------------------------- SCHEMA
ORG = f'{{"@type":"Organization","@id":"{DOMAIN}#org","name":"DataLegacy","url":"{DOMAIN}/","email":"{EMAIL}","description":"Advisory firm helping established companies license their historical operational records to AI labs.","founder":[{{"@type":"Person","name":"Justin Lubert"}},{{"@type":"Person","name":"Joshua Scheibe"}}],"logo":"{DOMAIN}/logo.svg"}}'
SITE = f'{{"@type":"WebSite","@id":"{DOMAIN}#site","url":"{DOMAIN}/","name":"DataLegacy","publisher":{{"@id":"{DOMAIN}#org"}}}}'
SERVICE = f'{{"@type":"Service","name":"Business data licensing advisory","provider":{{"@id":"{DOMAIN}#org"}},"serviceType":"Data licensing advisory","areaServed":["US","GB","CA"],"audience":{{"@type":"Audience","audienceType":"Owners of established businesses with 3+ years of digital operational records"}}}}'
def schema(*parts):
    return '<script type="application/ld+json">{"@context":"https://schema.org","@graph":[' + ",".join(parts) + ']}</script>'
import json as _json
FAQ_LD = _json.dumps({"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]})

PAGES["index"] = dict(title="DataLegacy — License your business records to AI labs",
 desc="AI labs pay to license the operational records established companies built over decades. DataLegacy represents the owner: anonymized, controlled, $0 upfront, success fee only when a lab pays.",
 main=HOME, schema=schema(ORG,SITE,SERVICE), robots="")
PAGES["how-it-works"] = dict(title="How it works — DataLegacy",
 desc="Six steps from first call to payout: engagement in writing, a system manifest with no records involved, written buyer offers, your approval every time, and records that never touch our servers.",
 main=HOW, schema=schema(ORG,SITE), robots="")
PAGES["apply"] = dict(title="Apply — DataLegacy",
 desc="Find out whether your company's records qualify for AI licensing. A few questions, no data shared, free and confidential.",
 main=APPLY, schema=schema(ORG,SITE), robots="")
PAGES["request-a-call"] = dict(title="Request a call — DataLegacy",
 desc="Request a free, confidential 30-minute call with a DataLegacy founder. You share no data and there is no obligation.",
 main=CALL, schema=schema(ORG,SITE), robots="")
PAGES["contact"] = dict(title="Contact — DataLegacy",
 desc="Contact DataLegacy. Questions about licensing your business records to AI labs, answered by the founders within one business day.",
 main=CONTACT, schema=schema(ORG,SITE), robots="")
PAGES["thank-you"] = dict(title="Thank you — DataLegacy",
 desc="Your request has been received.", main=THANKS, schema=schema(ORG,SITE),
 robots='<meta name="robots" content="noindex,follow">')


# ---------------------------------------------------------------- LEGAL PAGES
EFF = "Effective November 28, 2026"

PRIVACY = f"""
<section class="hero slim"><div class="wrap">
  <p class="eyebrow mono">Privacy</p>
  <h1>Privacy Policy</h1>
  <p class="lede">Plain language, like everything else we do. This policy covers the DataLegacy website and the information you choose to send us.</p>
  <p class="mono tiny">{EFF}</p>
</div></section>
<section class="sec"><div class="wrap narrow legal">
  <h2>What we collect</h2>
  <p>If you submit a form, we receive what you type: your name, email, phone number if you give it, company name, and the answers you provide about your business and systems. Our forms also record how you found us (for example, which ad or search brought you here) so we know what is working.</p>
  <p>Like most websites, we and our service providers may use cookies and similar technologies to measure site traffic and advertising performance, including tools from Google and Meta. You can limit or block cookies in your browser settings at any time.</p>
  <h2>How we use it</h2>
  <p>To respond to you, schedule and prepare for calls, assess whether your records are a fit for licensing, and measure our own marketing. That is it. We do not sell your personal information.</p>
  <h2>Confidentiality</h2>
  <p>Information about your business is treated as confidential. Your identity and your details are never shared with a buyer without your approval. We never ask you to send business records through this website, and you should not.</p>
  <h2>Who processes it</h2>
  <p>Trusted providers operate parts of this site on our behalf: form handling, website hosting, scheduling, and analytics. Each receives only what it needs to do its job.</p>
  <h2>Retention and your choices</h2>
  <p>We keep submissions for as long as needed to evaluate and manage a potential engagement, then delete or anonymize them. Email <a href="mailto:info@datalegacy.io">info@datalegacy.io</a> at any time to ask what we hold about you, correct it, or have it deleted.</p>
  <h2>Other things worth knowing</h2>
  <p>This site is intended for business owners and is not directed to anyone under 18. If we update this policy, the new version is posted here with a new effective date. Questions go to <a href="mailto:info@datalegacy.io">info@datalegacy.io</a>.</p>
</div></section>
"""

TERMS = f"""
<section class="hero slim"><div class="wrap">
  <p class="eyebrow mono">Terms</p>
  <h1>Terms of Service</h1>
  <p class="lede">The ground rules for using this website.</p>
  <p class="mono tiny">{EFF}</p>
</div></section>
<section class="sec"><div class="wrap narrow legal">
  <h2>What this site is</h2>
  <p>This website describes DataLegacy's advisory services and lets you request a conversation. It is informational. Nothing on it is an offer, a valuation, or a promise of any outcome. All figures, examples and timelines shown are illustrative or indicative; final offers, if any, are determined by buyer demand, and some companies receive no offer.</p>
  <h2>No professional advice</h2>
  <p>DataLegacy is not a law firm, accounting firm or investment adviser, and nothing on this site is legal, tax or investment advice. Consult your own attorney and CPA before entering any licensing transaction. Using this site or speaking with us does not create an engagement; we work together only under a written agreement signed by both sides.</p>
  <h2>Your submissions</h2>
  <p>Information you submit is handled as described in our <a href="privacy.html">Privacy Policy</a>. Do not send business records, trade secrets or regulated data through this website; the process is designed so that records never pass through us.</p>
  <h2>Our content</h2>
  <p>The DataLegacy name, mark and the content of this site belong to DataLegacy. You may not copy, scrape or reuse them for commercial purposes without written permission, and you agree not to misuse the site or interfere with its operation.</p>
  <h2>Third parties</h2>
  <p>Links to third-party sites and references to third-party announcements are provided for context. We do not control them and are not responsible for their content.</p>
  <h2>Disclaimers and liability</h2>
  <p>The site is provided as is, without warranties of any kind. To the fullest extent permitted by law, DataLegacy is not liable for any indirect, incidental or consequential damages arising from your use of this site.</p>
  <h2>Changes and contact</h2>
  <p>We may update these terms; the current version is always posted here with its effective date. Questions go to <a href="mailto:info@datalegacy.io">info@datalegacy.io</a>.</p>
</div></section>
"""

ACCESS = f"""
<section class="hero slim"><div class="wrap">
  <p class="eyebrow mono">Accessibility</p>
  <h1>Accessibility statement</h1>
  <p class="lede">This site should work for every owner, whatever device or assistive technology they use.</p>
  <p class="mono tiny">{EFF}</p>
</div></section>
<section class="sec"><div class="wrap narrow legal">
  <h2>Our standard</h2>
  <p>We build toward the Web Content Accessibility Guidelines (WCAG) 2.1, Level AA, and review the site against them as it changes.</p>
  <h2>What the site does</h2>
  <p>Semantic headings and landmarks for screen readers; labels on every form field; a keyboard-operable menu, toggles and forms with visible focus; a color palette checked for contrast on both light and dark grounds; text that scales with your browser settings; and full support for reduced-motion preferences &mdash; if your device asks for less motion, every animation on this site turns off.</p>
  <h2>Known limitations</h2>
  <p>Some decorative elements, such as background line work and illustrative charts, are visual by nature; the information they carry is always also present as text.</p>
  <h2>Tell us</h2>
  <p>If anything on this site is hard to use, or you need any content in another format, email <a href="mailto:info@datalegacy.io">info@datalegacy.io</a> and we will fix it or provide it another way.</p>
</div></section>
"""

SCENARIOS = """
<div class="snapnav"><button class="snapbtn" data-snap="-1" aria-label="Previous scenario">&larr;</button><button class="snapbtn" data-snap="1" aria-label="Next scenario">&rarr;</button></div>
<div class="snapwrap" id="snapwrap" tabindex="0" aria-label="Illustrative engagement scenarios">
  <article class="scard"><span class="tag mono">ILLUSTRATIVE SCENARIO</span>
    <h3 class="serif">The regional logistics company</h3>
    <dl class="mono srows"><div><dt>TEAM</dt><dd>60 desk employees</dd></div><div><dt>HISTORY</dt><dd>12 years &middot; dispatch, fleet, invoicing</dd></div><div><dt>SYSTEMS</dt><dd>TMS, QuickBooks, email</dd></div></dl>
    <p>Hundreds of thousands of dispatch and delivery records tracing full workflows from order to invoice. A manifest like this draws exclusive interest, because connected end-to-end operations are exactly what labs train agents on.</p>
  </article>
  <article class="scard"><span class="tag mono">ILLUSTRATIVE SCENARIO</span>
    <h3 class="serif">The specialist accounting firm</h3>
    <dl class="mono srows"><div><dt>TEAM</dt><dd>14 professionals</dd></div><div><dt>HISTORY</dt><dd>15 years &middot; engagements, workpapers, email</dd></div><div><dt>SYSTEMS</dt><dd>Practice management, Outlook</dd></div></dl>
    <p>A small team, but deep records of judgment-heavy work. Client-identifying material is left out under confidentiality clauses; the engagement workflows are the asset. Specialist firms like this qualify from 10 to 15 professionals.</p>
  </article>
  <article class="scard"><span class="tag mono">ILLUSTRATIVE SCENARIO</span>
    <h3 class="serif">The wound-down construction firm</h3>
    <dl class="mono srows"><div><dt>TEAM</dt><dd>90 at peak &middot; now closed</dd></div><div><dt>HISTORY</dt><dd>20 years &middot; bids, projects, change orders</dd></div><div><dt>SYSTEMS</dt><dd>Procore archives, accounting exports</dd></div></dl>
    <p>The company closed; the archives remain. Two decades of bids, project histories and change orders become a clean, one-time licensing conversation &mdash; often the simplest deals of all, because the records are complete and nothing is still moving.</p>
  </article>
</div>
<p class="mono tiny">Illustrative profiles, not past clients. No outcomes are implied or guaranteed; whether records like these receive offers is determined by buyer demand.</p>
"""

SCEN_SEC = '<section class="sec dark"><div class="wrap"><p class="eyebrow mono">How it plays out</p><h2>Three owners, three kinds of records</h2><p class="lead">Swipe through how a licensing conversation takes shape for different businesses.</p>' + SCENARIOS + '</div></section>'

MARKET = """
<section class="sec"><div class="wrap">
  <p class="eyebrow mono">The market</p>
  <h2>This is already happening</h2>
  <p class="lead">Verifiable, public and recent &mdash; read the sources yourself.</p>
  <div class="mkt">
    <a class="mcard" href="https://www.morningstar.com/news/business-wire/20261008780808/micro1-announces-1-billion-enterprise-ai-data-commitment" target="_blank" rel="noopener"><span class="mono msrc">BUSINESS WIRE &middot; OCT 9, 2026</span><span class="serif mhead">micro1 announces $1 billion enterprise AI data commitment.</span><span class="mono mlink">Read the release &rarr;</span></a>
    <a class="mcard" href="https://www.businessinsider.com/micro1-invests-license-data-ai-model-development-2026-10" target="_blank" rel="noopener"><span class="mono msrc">BUSINESS INSIDER &middot; OCT 2026</span><span class="serif mhead">A $1 billion bet on licensing companies' data for AI development.</span><span class="mono mlink">Read the coverage &rarr;</span></a>
    <a class="mcard" href="https://www.micro1.ai/company-data" target="_blank" rel="noopener"><span class="mono msrc">MICRO1 &middot; PROGRAM PAGE</span><span class="serif mhead">Published partnership tiers for enterprise datasets, from $100K+ to $1M+.</span><span class="mono mlink">See the program &rarr;</span></a>
  </div>
</div></section>
"""

FAQPAGE = """
<section class="hero slim"><div class="wrap">
  <p class="eyebrow mono">Questions</p>
  <h1>Questions owners ask</h1>
  <p class="lede">Plain answers to everything owners raise before a first call. Anything else, ask on the call &mdash; there's no obligation.</p>
</div></section>
<section class="sec"><div class="wrap">
  {faq_html}
  <div class="ctarow" style="margin-top:28px"><a class="btn btn-gold" href="request-a-call.html">Request a Confidential Call</a><a class="btn btn-line" href="how-it-works.html">See How It Works</a></div>
</div></section>
""".format(faq_html=faq_html)

PAGES["faq"] = dict(title="FAQ — Licensing business records to AI labs — DataLegacy",
 desc="Is it legitimate? Will employee or customer information be exposed? What are business records worth to AI labs? Who are the buyers? Plain answers for business owners.",
 main=FAQPAGE, schema=schema(ORG,SITE,FAQ_LD), robots="")

PAGES["how-it-works"]["main"] = PAGES["how-it-works"]["main"].replace('<section class="sec" id="questions">', SCEN_SEC + MARKET + '<section class="sec" id="questions">', 1)

PAGES["404"] = dict(title="Page not found — DataLegacy",
 desc="That page does not exist.",
 main="""
<section class="hero slim"><div class="wrap">
  <p class="eyebrow mono">404</p>
  <h1>That page isn't here</h1>
  <p class="lede">The link may be old or mistyped. Everything on this site is one tap away below.</p>
  <div class="ctarow"><a class="btn btn-gold" href="index.html">Back to Home</a><a class="btn btn-line" href="how-it-works.html">How It Works</a><a class="btn btn-line" href="request-a-call.html">Request a Call</a></div>
</div></section>
""", schema=schema(ORG,SITE), robots='<meta name="robots" content="noindex,follow">')

PAGES["privacy"] = dict(title="Privacy Policy — DataLegacy",
 desc="How DataLegacy handles the information you submit: what we collect, how we use it, confidentiality, and your choices.",
 main=PRIVACY, schema=schema(ORG,SITE), robots="")
PAGES["terms"] = dict(title="Terms of Service — DataLegacy",
 desc="The ground rules for using the DataLegacy website: informational only, no professional advice, indicative figures, and how submissions are handled.",
 main=TERMS, schema=schema(ORG,SITE), robots="")
PAGES["accessibility"] = dict(title="Accessibility — DataLegacy",
 desc="DataLegacy's accessibility statement: WCAG 2.1 AA target, what the site supports, and how to reach us if something is hard to use.",
 main=ACCESS, schema=schema(ORG,SITE), robots="")

# ---------------------------------------------------------------- WRITE
os.makedirs(OUT, exist_ok=True)
os.makedirs(OUT+"/css", exist_ok=True)
os.makedirs(OUT+"/js", exist_ok=True)

for slug,p in PAGES.items():
    canon = DOMAIN + "/" + ("" if slug=="index" else slug)
    doc = (HEAD.replace("__TITLE__",p["title"]).replace("__DESC__",p["desc"])
        .replace("__CANON__",canon).replace("__ROBOTS__",p["robots"])
        .replace("__FAVICON__",FAVICON).replace("__SCHEMA__",p["schema"])
        .replace("__MARK__",MARK)
        + p["main"]
        + FOOT.replace("__MARKREV__",MARK_REV).replace("__EMAIL__",EMAIL))
    open(f"{OUT}/{slug}.html","w").write(doc)

open(OUT+"/logo.svg","w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#1C3A2D"/><rect x="16" y="13" width="32" height="5" fill="#F3F4ED"/><rect x="16" y="24" width="22" height="5" fill="#F3F4ED"/><rect x="16" y="35" width="28" height="5" fill="#A9894B"/><rect x="16" y="46" width="14" height="5" fill="#F3F4ED"/></svg>')
open(OUT+"/robots.txt","w").write(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
urls = "".join(f"<url><loc>{DOMAIN}/{'' if s=='index' else s}</loc></url>" for s in PAGES if s not in ("thank-you","404"))
open(OUT+"/sitemap.xml","w").write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>')
open(OUT+"/llms.txt","w").write(f"""# DataLegacy
> DataLegacy is an advisory firm that helps established companies license their historical operational records to AI labs. It represents the business owner only, charges nothing upfront, and earns a success fee only from a closed license.

- Records are anonymized; regulated data (PHI, PCI) is stripped before transmission; owners approve every buyer and term.
- Records move directly from the company to the approved buyer. DataLegacy never holds, stores or reads raw business records.
- Fit: US/UK/Canada companies, 20+ employees (specialists from 10–15), 3+ years operating, digital systems holding thousands of records, clear rights to the data.
- Contact: {EMAIL}

## Pages
- [Home]({DOMAIN}/): what the asset is, who qualifies, fees
- [How it works]({DOMAIN}/how-it-works): six-step process, privacy & control, FAQ
- [Apply]({DOMAIN}/apply) · [Request a call]({DOMAIN}/request-a-call) · [Contact]({DOMAIN}/contact)
""")
open(OUT+"/vercel.json","w").write('{"cleanUrls": true, "trailingSlash": false}')
print("pages written:", list(PAGES))
