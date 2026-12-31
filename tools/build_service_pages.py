"""
Build the ASKN & Co. LLP service pages: services/<slug>/index.html.

    py tools/build_service_pages.py

Page content lives in SERVICES below. After running, also run tools/build_articles.py to refresh sitemap.xml.
"""
import json, re
from pathlib import Path
from urllib.parse import quote

SITE = Path(__file__).resolve().parent.parent
BASE = "https://asknandco.com"
PHONE_1, PHONE_1_TEL = "+91 98495 41701", "+919849541701"
EMAIL = "office@asknca.com"
ADDRESS_HTML = ("C1, Spaces &amp; More Business Park @ Madhapur # 2, Plot # 27, Shilpi Enclave, "
                "Durgam Cheruvu, Inorbit Mall Rd, Madhapur, Hyderabad, Telangana 500081")

AREAS = ["Madhapur", "HITEC City", "Gachibowli", "Kondapur", "Jubilee Hills", "Banjara Hills",
         "Financial District", "Nanakramguda", "Kokapet", "Narsingi", "Manikonda", "Miyapur",
         "Kukatpally", "Serilingampally", "Begumpet", "Secunderabad"]

SERVICES = [
  {
    "slug": "fast-ds-2026-foreign-asset-disclosure-hyderabad",
    "nav": "FAST-DS 2026 Foreign Asset Disclosure",
    "title": "FAST-DS 2026 CA Firm &amp; Filing Help in Hyderabad | ASKN &amp; Co.",
    "desc": "CA firm for FAST-DS (FASTDS) 2026 in Madhapur, Hyderabad: eligibility, valuation, Form 1 and payment. 60+ cases handled. Declarations close 31 Jan 2027.",
    "h1": "FAST-DS 2026 CA Firm in Hyderabad: Filing Help for Foreign Asset &amp; Income Disclosure",
    "lead": "Foreign shares, RSUs, bank accounts or income left out of your past returns? The one-time FAST-DS 2026 scheme closes on 31 January 2027. We check your eligibility, value your assets, file your declaration and see it through to the final certificate.",
    "hero_note": 'Declarations close <strong>31 January 2027</strong> <span data-countdown="2027-01-31T23:59:59+05:30"></span>',
    "service_type": "FAST-DS 2026 foreign asset and income disclosure",
    "wa_message": "Hello ASKN & Co. LLP, I need help with a FAST-DS 2026 foreign asset declaration.",
    "intro": [
      "The Foreign Assets of Small Taxpayers Disclosure Scheme, 2026 (FAST-DS 2026) gives residents a one-time chance to regularise foreign assets and foreign income that were not reported in their income tax returns. Where the money was already taxed in India, or earned abroad while you were non-resident, and only Schedule FA was missed, the cost is a flat fee of <strong>₹1 lakh</strong> for assets up to ₹5 crore. Where foreign income was never taxed, the cost is <strong>60%</strong> — tax of 30% and an equal additional amount — for assets and income up to ₹1 crore. Both routes give immunity from penalty and prosecution under the Black Money Act, which otherwise carries a penalty of ₹10 lakh for every year of non-disclosure and tax and penalty of up to 120%.",
      "The scheme is designed for exactly the people we advise every day in Hyderabad: technology employees holding RSUs and ESOPs of a foreign parent, returning NRIs with old bank and retirement accounts abroad, and families of students and professionals who worked overseas. Choosing the wrong route, or valuing a bank account at its balance instead of its total deposits, can make a declaration invalid or far more expensive — and an amount paid under the scheme is never refunded. ASKN &amp; Co. LLP reviews your residential status year by year, lists every foreign asset, values it under the scheme rules as on 31 March 2026, recommends the route, files Form 1 and tracks the order, payment and final certificate. Read our full guide to <a href=\"/articles/fast-ds-2026-foreign-assets-income-disclosure-scheme/\">FAST-DS 2026, foreign assets and foreign income</a> and to <a href=\"/articles/rsu-esop-tax-schedule-fa-india/\">RSU and ESOP tax and Schedule FA</a>.",
    ],
    "handle_title": "What we handle",
    "handle": [
      "Residential status review for every year in question",
      "Inventory of foreign bank, brokerage, RSU, ESOP and retirement accounts",
      "Check of what was and was not reported in past returns",
      "Choice of route — ₹1 lakh fee or 60% — and eligibility limits",
      "Valuation as on 31 March 2026 under the scheme rules",
      "Form 1 declaration filed before 31 January 2027",
      "Tracking of the Form 2 order and payment through ITNS 289",
      "Form 3 intimation and Form 4 certificate",
      "Schedule FA, FSI and Form 67 set up correctly for future returns",
      "Advice where a notice on foreign assets has already been received",
    ],
    "steps": [
      ("Eligibility call", "We confirm whether you need the scheme at all, which route applies, and the documents needed. Many people find a revised or updated return is enough."),
      ("Collect &amp; value", "Statements for every foreign account and holding are collected, and each asset is valued as on 31 March 2026 under the scheme rules."),
      ("Declare", "Form 1 is prepared, reviewed with you line by line and filed on the e-filing portal before 31 January 2027."),
      ("Pay &amp; close", "We check the Form 2 order, guide the payment, file Form 3 and obtain the Form 4 certificate — then keep your future returns compliant."),
    ],
    "faq": [
      ("Which CA firm can help with FAST-DS (FASTDS) 2026 in Hyderabad?", "ASKN &amp; Co. LLP, Chartered Accountants at Madhapur, Hyderabad, handles FAST-DS 2026 declarations end to end: eligibility check, valuation, Form 1, payment and the final certificate, for technology employees with RSUs, returning NRIs and families with foreign accounts. We have handled more than 60 FAST-DS cases. FASTDS, FAST DS and FAST-DS all mean the same scheme. To compare any firm, use our <a href=\"/articles/fast-ds-2026-how-to-choose-ca-firm-questions-to-ask/\">ten questions to ask a CA firm for FAST-DS</a>."),
      ("What is the last date for FAST-DS 2026?", "Declarations in Form 1 must be filed on or before 31 January 2027. The CBDT extended the date from 31 December 2026 by Notification No. 169/2026, dated 30 December 2026. Payment is made later, within the time allowed after the department issues its order in Form 2."),
      ("Who should use FAST-DS 2026?", "Residents who held foreign assets — shares, RSUs, ESOPs, bank or brokerage accounts, retirement accounts or property — or earned foreign income that was not reported in their returns for any year up to 31 March 2026. Technology employees, returning NRIs and families of students who studied or worked abroad are the most common cases."),
      ("How much does FAST-DS cost?", "A flat fee of ₹1 lakh where the asset (up to ₹5 crore) was bought from income already taxed in India or earned while non-resident, and only Schedule FA reporting was missed. Where foreign income was never taxed, 60% of the value of the asset and income, up to ₹1 crore. Our professional fee is quoted upfront after the eligibility call."),
      ("Do I need FAST-DS if my foreign assets are small?", "Not always. The ₹10 lakh penalty and prosecution under the Black Money Act do not apply where foreign assets other than immovable property were within ₹20 lakh in total, but the income still has to be taxed and future returns must report the assets. We tell you whether the scheme is worth using in your case."),
      ("Can NRIs use FAST-DS 2026?", "Yes, if they were resident in India in the year the foreign income arose or the asset was acquired. Returning NRIs who became resident and did not report their overseas accounts are among those the scheme is meant for."),
      ("I have already received a notice about foreign assets. Can I still declare?", "It depends on the notice and the proceedings. The scheme cannot be used where a Black Money Act assessment for that year is complete, among other exclusions. Contact us with the notice before filing anything."),
      ("Can you help if I am outside Hyderabad or abroad?", "Yes. The entire process is online. We work with clients across India and overseas by phone, WhatsApp, email and video call."),
    ],
    "lead_form": {
      "overline": "FAST-DS 2026 · CLOSES 31 DECEMBER",
      "heading": "Check if FAST-DS applies to you",
      "sub": "Send us a WhatsApp message with what you hold abroad — shares, RSUs, bank or retirement accounts, property or income — and since when. A Chartered Accountant will reply, usually the same working day, to confirm whether you need the scheme, which route applies and what it will cost.",
      "points": ["Eligibility and route checked before anything is filed", "Valuation under the scheme rules, done right the first time", "Form 1 filed before 31 January 2027, then tracked to the Form 4 certificate"],
      "whatsapp_only": True,
      "wa_text": "Hello ASKN & Co. LLP, I need help with a FAST-DS 2026 foreign asset declaration. What I hold abroad: ",
      "card_title": "Message a Chartered Accountant on WhatsApp",
      "card_sub": "Tap the button, add a line about what you hold abroad, and send. You can also call us directly.",
      "wa_button": "WhatsApp a CA",
      "wa_note": "Prefer email? Write to <a href=\"mailto:office@asknca.com\">office@asknca.com</a>. Everything you share is confidential.",
    },
  },
  {
    "slug": "income-tax-notice-reply-hyderabad",
    "nav": "Income Tax Notices",
    "title": "Income Tax Notice Reply CA in Hyderabad | ASKN &amp; Co. LLP",
    "desc": "Received an income tax notice? ASKN &amp; Co. LLP, Chartered Accountants in Madhapur, Hyderabad, drafts replies to scrutiny, reassessment, demand and penalty notices and represents you before the Assessing Officer.",
    "h1": "Income Tax Notice Reply &amp; Scrutiny Assessment in Hyderabad",
    "lead": "Partner-led replies to income tax notices, scrutiny and faceless assessments, reassessment and demand notices — prepared by Chartered Accountants in Madhapur, Hyderabad.",
    "service_type": "Income tax notice reply and assessment representation",
    "intro": [
      "An income tax notice is not something to file away. Every notice carries a deadline, and a missed or poorly drafted reply can turn a simple query into an addition, a demand and penalty proceedings. ASKN &amp; Co. LLP reviews the notice, reconciles your records with the department's data (AIS, TIS and Form 26AS), and drafts a reply that sets out the facts and the legal position clearly.",
      "We handle notices for salaried individuals, NRIs, business owners, firms, LLPs, companies and trusts. Most assessments today are faceless, so we respond on the income tax e-filing portal on your behalf, wherever you are. Notices for earlier years continue under the Income-tax Act, 1961, while the Income-tax Act, 2025 applies from tax year 2026-27; we work under both.",
    ],
    "handle_title": "Notices we handle",
    "handle": [
      "Scrutiny assessment notices — section 143(2) and 142(1)",
      "Reassessment and escaped-income notices — sections 148 and 148A",
      "Defective return notices — section 139(9)",
      "Intimations and adjustments under section 143(1)",
      "Outstanding demand notices and rectification under section 154",
      "Penalty proceedings for under-reporting and misreporting",
      "AIS / high-value transaction mismatches and e-verification",
      "TDS / TCS default notices and short-deduction demands",
      "Faceless assessment and video-hearing representation",
      "Post-search and survey assessments",
    ],
    "steps": [
      ("Review the notice", "We confirm the section, the assessment year, the deadline and the validity of the notice (including its DIN)."),
      ("Reconcile the data", "We compare your return with AIS, TIS and Form 26AS and collect the documents that answer the query."),
      ("Draft the reply", "A written reply with supporting evidence and the relevant law and case law, reviewed by a partner."),
      ("File and represent", "We file on the e-filing portal, attend hearings and handle follow-up questions until the proceeding closes."),
    ],
    "faq": [
      ("What should I do first when I receive an income tax notice?", "Note the reply deadline, check which section the notice is issued under and do not ignore it. Share the notice and your return with us — we will tell you what it means and what documents are needed, usually within one working day."),
      ("How much time do I get to reply to an income tax notice?", "The deadline is stated in the notice itself and is often between 7 and 30 days. Where more time is genuinely needed, an adjournment can be requested on the portal, but it should be sought before the deadline expires."),
      ("Can you reply to faceless assessment notices for clients outside Hyderabad?", "Yes. Faceless assessments are handled entirely online through the income tax portal, so we represent clients across India. Clients in Hyderabad can also meet us at our Madhapur office."),
      ("What if the assessment order goes against me?", "You can appeal to the Commissioner of Income Tax (Appeals) and, if required, to the ITAT. We also help with stay of demand while the appeal is pending. See our <a href=\"/services/income-tax-appeals-litigation-hyderabad/\">income tax appeals</a> page."),
      ("Do I need to visit your office?", "No. Most notice work is done over email, phone and WhatsApp. You are welcome to meet the partners at our Madhapur office, close to HITEC City and Inorbit Mall."),
    ],
  },
  {
    "slug": "income-tax-appeals-litigation-hyderabad",
    "nav": "Income Tax Appeals",
    "title": "Income Tax Appeals in Hyderabad: CIT(A), NFAC &amp; ITAT | ASKN &amp; Co.",
    "desc": "Income tax appeals in Hyderabad: Form 35 before CIT(A)/NFAC, Form 36 before ITAT, stay of demand and penalty appeals by Chartered Accountants.",
    "h1": "Income Tax Appeals in Hyderabad: CIT(A), NFAC and ITAT Appeal Lawyers and CAs",
    "lead": "Appeals, written submissions and representation before the CIT(A), the National Faceless Appeal Centre and the Income Tax Appellate Tribunal, Hyderabad Bench.",
    "service_type": "Income tax appeals and litigation",
    "intro": [
      "Tax litigation is a core practice at ASKN &amp; Co. LLP. When an assessment order makes additions you disagree with, we prepare the appeal, frame the grounds, and draft detailed written submissions supported by evidence and judicial precedent — the work that actually decides the outcome at the appellate stage.",
      "We represent clients before the Commissioner of Income Tax (Appeals) and the Joint Commissioner (Appeals), including faceless appeals through NFAC, and before the Income Tax Appellate Tribunal. Where a matter needs to go to the High Court, we work alongside senior counsel on the record and the arguments.",
    ],
    "handle_title": "What we handle",
    "handle": [
      "Appeals before CIT(A) / JCIT(A) — Form 35 and statement of facts",
      "Faceless appeals before the National Faceless Appeal Centre (NFAC)",
      "Appeals and cross-objections before ITAT Hyderabad",
      "Written submissions, paper books and case-law compilations",
      "Applications for additional evidence (Rule 46A)",
      "Stay of demand applications before the AO and appellate authorities",
      "Penalty appeals and appeals against rectification orders",
      "Revision petitions and rectification applications",
      "Dispute-resolution and settlement schemes as notified",
      "High Court writ and appeal support with counsel",
    ],
    "steps": [
      ("Study the order", "We read the assessment order and the full record to identify every addition that can be challenged."),
      ("File the appeal", "Grounds of appeal and statement of facts are drafted and filed within the limitation period."),
      ("Protect against recovery", "Where needed, we apply for a stay of the disputed demand while the appeal is heard."),
      ("Argue the case", "Detailed written submissions, evidence and precedent, followed by hearings until the order is passed."),
    ],
    "faq": [
      ("What is the time limit to file an income tax appeal before CIT(A)?", "An appeal before the CIT(A) generally has to be filed within 30 days of receiving the assessment or penalty order. Appeals filed late need a condonation request explaining the delay, so it is best to contact us as soon as the order arrives."),
      ("What is the time limit to appeal to the ITAT?", "An appeal to the Income Tax Appellate Tribunal is generally filed within 60 days of receiving the CIT(A) order. The department can also appeal, in which case you can file cross-objections."),
      ("Can I get a stay on the tax demand while my appeal is pending?", "Yes, a stay can be requested. Under CBDT guidelines the Assessing Officer generally expects a part of the disputed demand — commonly 20% — to be paid, although a lower amount can be sought where the case merits it."),
      ("What is the fee for filing an income tax appeal?", "The appeal fee before the CIT(A) is Rs 250, Rs 500 or Rs 1,000 depending on the total income assessed, and Rs 250 where the appeal is not about computing total income. The ITAT fee is Rs 500, Rs 1,500 or 1% of the assessed income up to Rs 10,000. See our guides to <a href=\"/articles/income-tax-appeal-cit-appeals-form-35-time-limit-fee/\">Form 35</a> and the <a href=\"/articles/itat-appeal-form-36-time-limit-fee-hyderabad/\">ITAT appeal</a>."),
      ("Do I have to pay the tax before filing an appeal?", "You must pay the tax on the income you returned. You do not have to pay the whole disputed demand to file the appeal, but you may be asked to pay part of it, commonly 20%, to get a stay of recovery. See our guide to <a href=\"/articles/stay-of-income-tax-demand-appeal-pending-section-220-6/\">stay of demand</a>."),
      ("Can a Chartered Accountant appear before the ITAT?", "Yes. Chartered Accountants are authorised representatives before the CIT(A) and the ITAT. Our partners appear before ITAT Hyderabad and handle appeals for clients across India."),
      ("Do you also handle GST appeals?", "Yes. Our GST partners represent clients before GST appellate authorities and the GST Appellate Tribunal. See <a href=\"/services/gst-consultant-hyderabad/\">GST services</a>."),
    ],
  },
  {
    "slug": "gst-consultant-hyderabad",
    "nav": "GST Services",
    "title": "GST Consultant in Hyderabad — Registration, Returns &amp; Notices | ASKN &amp; Co. LLP",
    "desc": "GST registration, monthly returns, annual returns (GSTR-9/9C), refunds, ITC reconciliation, show cause notice replies and GST appeals. GST consultants in Madhapur, Hyderabad.",
    "h1": "GST Consultants in Hyderabad — Compliance, Notices &amp; Appeals",
    "lead": "End-to-end GST support for businesses in Hyderabad: registration, returns, reconciliations, refunds, departmental audits, notices and appeals.",
    "service_type": "GST compliance, advisory and litigation",
    "intro": [
      "GST compliance is monthly, detailed and unforgiving: a mismatch between your books, GSTR-1, GSTR-3B and GSTR-2B is often all it takes to trigger a notice. ASKN &amp; Co. LLP runs GST compliance for businesses of every size and reconciles the numbers every period, so problems are fixed before the department finds them.",
      "When notices do arrive — scrutiny under ASMT-10, pre-show-cause intimations in DRC-01A, or show cause notices under sections 73 and 74 — our GST partners draft the replies and represent you before the proper officer, the Appellate Authority and the GST Appellate Tribunal.",
    ],
    "handle_title": "GST services",
    "handle": [
      "GST registration, amendments and cancellation",
      "Monthly and quarterly returns — GSTR-1, GSTR-3B, CMP-08",
      "Annual return and reconciliation statement — GSTR-9 and GSTR-9C",
      "Input tax credit reconciliation with GSTR-2B and purchase books",
      "GST refunds — exports, SEZ supplies and inverted duty structure",
      "E-invoicing and e-way bill advisory",
      "Replies to ASMT-10, DRC-01A and show cause notices (sections 73/74)",
      "Departmental GST audit and investigation support",
      "Appeals before the Appellate Authority and GST Appellate Tribunal",
      "GST and RERA advisory for real estate developers",
    ],
    "steps": [
      ("Health check", "We review your registrations, returns and ITC position and flag gaps and exposures."),
      ("Set the routine", "A monthly calendar for data collection, reconciliation and filing, with reminders well before due dates."),
      ("File and reconcile", "Returns are filed on time and reconciled with your books and GSTR-2B every period."),
      ("Defend when needed", "Notices, audits and appeals are handled by partners who practise GST litigation."),
    ],
    "faq": [
      ("Do I need GST registration?", "Registration is required once your aggregate turnover crosses the threshold that applies to your state and to whether you supply goods or services, and in certain cases — such as inter-state supplies of goods or selling through e-commerce operators — regardless of turnover. Tell us about your business and we will confirm whether you need to register."),
      ("How long do I have to reply to a GST show cause notice?", "Show cause notices usually allow 30 days for a reply. It is important to reply in writing with documents and to ask for a personal hearing, because the reply forms the record for any later appeal."),
      ("What is the time limit for a GST appeal?", "An appeal to the first Appellate Authority is generally filed within three months of the order, with a mandatory pre-deposit of a part of the disputed tax. Further appeals lie to the GST Appellate Tribunal."),
      ("Can you handle monthly GST filings for a small business?", "Yes. We offer monthly retainers that cover returns, reconciliation and routine queries, so you have one team handling GST throughout the year."),
      ("Why is my ITC in GSTR-3B different from GSTR-2B?", "Differences usually come from suppliers filing late, invoices booked in a different period, blocked credits under section 17(5) or errors in the supplier's return. Our reconciliation identifies each difference and what to do about it."),
    ],
  },
  {
    "slug": "statutory-audit-hyderabad",
    "nav": "Audit &amp; Assurance",
    "title": "Statutory Audit &amp; Tax Audit Firm in Hyderabad | ASKN &amp; Co. LLP",
    "desc": "Statutory audits under the Companies Act, tax audits, internal audits and bank audits under Ind AS and IGAAP. Chartered Accountants in Madhapur, Hyderabad with Big Four audit experience.",
    "h1": "Statutory Audit, Tax Audit &amp; Assurance Services in Hyderabad",
    "lead": "Independent, partner-led audits under Ind AS and IGAAP for companies, LLPs, firms, trusts and banks in Hyderabad.",
    "service_type": "Statutory audit, tax audit and assurance",
    "intro": [
      "ASKN &amp; Co. LLP conducts statutory audits under the Companies Act, 2013, tax audits under the Income-tax Act, and internal, concurrent and stock audits. Our audit partners have worked on audits under both Ind AS and IGAAP, and one partner brings experience from the statutory audit division of a Big Four firm.",
      "We plan each audit around your business, agree the timeline at the start, and communicate findings early, so there are no surprises when the report is signed. Clients get an audit that meets regulatory standards and practical recommendations to tighten controls.",
    ],
    "handle_title": "Audit and assurance services",
    "handle": [
      "Statutory audit of private and public companies",
      "Tax audit and Form 3CA / 3CB / 3CD reporting",
      "Ind AS and IGAAP financial statement audits",
      "CARO reporting and internal financial controls",
      "LLP, partnership, society and trust audits",
      "Internal audit and process reviews",
      "Concurrent, stock and revenue audits for banks",
      "Financial due diligence",
      "Certifications — net worth, turnover, Form 15CB and others",
    ],
    "steps": [
      ("Plan", "We understand your business, assess risks and agree the scope and timeline."),
      ("Test", "Fieldwork on controls, transactions and balances, with queries shared as they arise."),
      ("Discuss", "Draft findings and adjustments are discussed with management before the report is finalised."),
      ("Report", "Audit report, CARO and tax audit reports issued, with a management letter on improvements."),
    ],
    "faq": [
      ("Is a statutory audit mandatory for a private limited company?", "Yes. Every company registered under the Companies Act, 2013 must have its accounts audited by a Chartered Accountant every year, regardless of turnover or profit."),
      ("When is a tax audit required?", "A tax audit is required when business turnover or professional receipts cross the limits prescribed under the Income-tax Act, with higher limits available where cash transactions are within 5% of the total. We will check whether it applies to you for the year."),
      ("Can the same firm do our statutory audit and tax audit?", "Yes. The statutory auditor commonly also carries out the tax audit, which saves time because the same records are examined once."),
      ("Do you audit LLPs and trusts?", "Yes. We audit LLPs, partnership firms, societies and charitable trusts, including audits required for registration and exemption purposes."),
    ],
  },
  {
    "slug": "itr-filing-tax-planning-hyderabad",
    "nav": "ITR Filing &amp; Tax Planning",
    "title": "ITR Filing &amp; Tax Planning CA in Hyderabad | ASKN &amp; Co. LLP",
    "desc": "Income tax return filing and tax planning for salaried employees, NRIs, ESOP/RSU holders, business owners and companies. Chartered Accountants in Madhapur, Hyderabad.",
    "h1": "Income Tax Return Filing &amp; Tax Planning in Hyderabad",
    "lead": "Accurate returns and year-round tax planning for individuals, NRIs, HUFs, businesses and companies — filed by Chartered Accountants, not software alone.",
    "service_type": "Income tax return filing and tax advisory",
    "intro": [
      "Many returns that later attract notices were simple to get right: foreign shares not reported, capital gains computed incorrectly, or income missing that the department already knows about from AIS. ASKN &amp; Co. LLP prepares every return after reconciling it with AIS and Form 26AS, so what you file matches what the department sees.",
      "Hyderabad's technology workforce often holds RSUs and ESOPs of foreign parent companies, foreign bank accounts and property in more than one city. We handle these well — from Schedule FA reporting and foreign tax credit to capital gains on property sales — and advise on old versus new regime choices and advance tax through the year.",
    ],
    "handle_title": "Who we file for",
    "handle": [
      "Salaried employees, including RSU / ESOP holders",
      "Foreign assets reporting (Schedule FA) and foreign tax credit (Form 67)",
      "NRIs — rental income, capital gains and DTAA relief",
      "Capital gains on property, shares and mutual funds",
      "Business owners, professionals and freelancers",
      "Partnership firms, LLPs and companies",
      "HUFs and trusts",
      "Revised and updated returns",
      "Advance tax computation and TDS returns",
      "Lower or nil TDS certificates for NRIs selling property",
    ],
    "steps": [
      ("Collect", "A short checklist of documents tailored to your sources of income."),
      ("Reconcile", "Your income is matched against AIS, TIS and Form 26AS before anything is filed."),
      ("Optimise", "We compare the old and new regimes and claim every deduction and exemption you are entitled to."),
      ("File and verify", "The return is filed, e-verified and tracked until processing and refund."),
    ],
    "faq": [
      ("What is the due date for filing my income tax return?", "For individuals who do not need a tax audit, the due date is generally 31 July after the end of the financial year; for taxpayers who require an audit it is generally 31 October. Dates can be extended by the government, so we track them for you."),
      ("Do I have to report foreign RSUs and shares in my ITR?", "Yes. Residents who hold foreign assets, including shares or RSUs of a foreign parent company and foreign bank accounts, must report them in Schedule FA even if no income arose. Non-reporting can attract penalties under the black money law."),
      ("Should I choose the old or the new tax regime?", "It depends on your income and deductions. Try our <a href=\"/#simulator\">regime simulator</a> for an estimate, and we will confirm the better option when preparing your return."),
      ("I am an NRI selling property in Hyderabad. What tax applies?", "The buyer has to deduct TDS on the sale price, often at a high rate. We compute the actual capital gains tax, help apply for a lower deduction certificate where appropriate, and file your return to claim any refund."),
    ],
  },
  {
    "slug": "company-incorporation-hyderabad",
    "nav": "Company Incorporation",
    "title": "Company Incorporation in Hyderabad — Pvt Ltd, LLP &amp; OPC | ASKN &amp; Co. LLP",
    "desc": "Company incorporation in Hyderabad by Chartered Accountants, from ₹8,000. Private limited, LLP and OPC registration with PAN, TAN, bank account and GST, handled end to end.",
    "h1": "Company Incorporation in Hyderabad — Private Limited, LLP &amp; OPC",
    "lead": "Register your private limited company, LLP or one person company with Chartered Accountants who also look after your tax, GST and compliance once you are up and running.",
    "service_type": "Company and LLP incorporation",
    "wa_message": "Hello ASKN & Co. LLP, I would like to incorporate a company.",
    "price": {"label": "Company incorporation from", "amount": "₹8,000", "value": 8000,
              "note": "Fixed fee, confirmed upfront"},
    "intro": [
      "Incorporating a company is quick on paper — a few online forms with the Ministry of Corporate Affairs. The decisions made at incorporation are what matter: the right structure, a name that will not clash with an existing trademark, the shareholding between founders, the authorised capital and a clear objects clause. These are expensive to change later. ASKN &amp; Co. LLP advises on each of them before filing, prepares the documents and handles the entire process through SPICe+ or FiLLiP. Once your documents are ready, incorporation is usually completed within one to two weeks.",
      "Most online incorporation services stop at the certificate. We do not. The first board meeting, the first auditor, share certificates, INC-20A, GST and professional tax registration, accounting and annual ROC compliance are all handled by the same partner-led team from day one. Founders can meet us at our office in Madhapur, close to HITEC City, or work with us entirely online — including NRI and foreign founders, and <a href=\"/services/foreign-subsidiary-incorporation-hyderabad/\">Indian subsidiaries of foreign companies</a>. Read our guides to the <a href=\"/articles/private-limited-company-registration-process-documents/\">registration process and documents</a>, the <a href=\"/articles/company-incorporation-dos-and-donts/\">dos and don'ts of incorporation</a> and <a href=\"/articles/private-limited-company-vs-llp/\">private limited company vs LLP</a>.",
    ],
    "handle_title": "What's included",
    "handle": [
      "Advice on the right structure — private limited, LLP or OPC",
      "Name search, trademark check and name reservation",
      "Digital signatures (DSC) and DIN for directors",
      "Drafting of the MoA and AoA, or the LLP agreement",
      "SPICe+ / FiLLiP filing with the MCA",
      "Certificate of incorporation with PAN and TAN",
      "Support with opening the company's bank account",
      "GST, professional tax and Udyam registration",
      "First board meeting, share certificates and INC-20A",
      "Incorporation for NRI and foreign founders and Indian subsidiaries",
    ],
    "steps": [
      ("Consult", "A free first call on your plans, to recommend the structure, capital and shareholding, with a fixed fee quote."),
      ("Collect documents", "A short checklist for each founder and the registered office, and digital signatures arranged."),
      ("File", "Name approval, the MoA and AoA or LLP agreement, and the incorporation application filed with the MCA."),
      ("Set up", "Certificate of incorporation, PAN and TAN, bank account, GST and the first compliances completed."),
    ],
    "faq": [
      ("How long does company incorporation take in Hyderabad?", "Usually one to two weeks once the documents and digital signatures are ready, subject to name approval and processing by the MCA."),
      ("What documents are needed to incorporate a company?", "For each director and shareholder: PAN, proof of identity, a recent address proof and a photograph. For the registered office: a recent utility bill, a no-objection letter from the owner and the rent agreement if the premises are rented."),
      ("How much does company incorporation cost in Hyderabad?", "Our fees for company incorporation start at ₹8,000, for a one person company. The fixed fee for a private limited company or LLP depends on the number of directors and shareholders (or partners), the authorised capital (which decides the stamp duty) and any add-ons such as GST registration or a trademark application. We confirm it in writing before we start, so there are no surprises."),
      ("Is there a minimum capital to register a private limited company?", "No. There is no minimum paid-up capital, and MCA fees are waived for authorised capital up to ₹15 lakh. Stamp duty on the MoA and AoA still applies."),
      ("Should I register a private limited company, an LLP or an OPC?", "A private limited company suits businesses that plan to raise equity or issue ESOPs. An LLP has lighter compliance and suits professional and closely held businesses. A one person company suits a single founder. We recommend a structure after understanding your plans — see our comparison of <a href=\"/articles/private-limited-company-vs-llp/\">private limited company vs LLP</a>."),
      ("Can NRIs or foreign nationals incorporate a company in India?", "Yes. At least one director must be resident in India, documents of foreign founders must be notarised or apostilled as required, and foreign investment must be reported to the RBI after shares are allotted. We handle the incorporation and the related filings — see <a href=\"/services/foreign-subsidiary-incorporation-hyderabad/\">foreign subsidiary and NRI incorporation</a>."),
      ("Do I need to visit your office to incorporate a company?", "No. The entire process is online. Founders in Hyderabad are welcome to meet us at our Madhapur office."),
    ],
    "lead_form": {
      "overline": "START YOUR COMPANY",
      "heading": "Get your company incorporated",
      "sub": "Send us a WhatsApp message about your business — what you do, how many founders and the type of entity you have in mind. A partner will usually reply within one working day with the structure we recommend, the documents needed and a fixed fee quote.",
      "whatsapp_only": True,
      "wa_text": "Hello ASKN & Co. LLP, I would like to incorporate a company. Type of entity (Pvt Ltd / LLP / OPC / not sure): ",
      "card_title": "Message a Chartered Accountant on WhatsApp",
      "card_sub": "Tap the button, add a line about your business, and send. You can also call us directly.",
      "wa_button": "WhatsApp us",
      "wa_note": "Prefer email? Write to <a href=\"mailto:office@asknca.com\">office@asknca.com</a>. We use your details only to respond to your enquiry.",
      "points": ["Free first consultation on the right structure", "Incorporation from ₹8,000 — fixed fee, quoted upfront", "One firm for incorporation, tax and compliance"],
      "select_label": "Type of entity",
      "select_name": "entity_type",
      "options": ["Private Limited Company", "LLP", "One Person Company (OPC)", "Not sure yet — need advice"],
      "service": "Company Incorporation",
      "subject": "New company incorporation enquiry — asknandco.com",
      "button": "Request a call back",
      "note": "We use your details only to respond to this enquiry.",
    },
  },
  {
    "slug": "foreign-subsidiary-incorporation-hyderabad",
    "nav": "Foreign Subsidiary &amp; NRI Incorporation",
    "title": "Foreign Subsidiary, NRI &amp; ODI Company Setup | ASKN &amp; Co. LLP",
    "desc": "Indian subsidiary of a foreign company, NRI company or overseas subsidiary (ODI) of an Indian company: incorporation, FDI/ODI, RBI filings and tax by Chartered Accountants.",
    "h1": "Foreign Subsidiary &amp; NRI Company Incorporation in Hyderabad",
    "lead": "For foreign companies setting up in India, NRI founders starting a company here and Indian companies setting up a subsidiary abroad — incorporation, RBI reporting, banking, tax and compliance, handled by one firm of Chartered Accountants in Madhapur.",
    "service_type": "Foreign subsidiary and NRI company incorporation",
    "wa_message": "Hello ASKN & Co. LLP, I would like to set up an Indian subsidiary / NRI-owned company.",
    "intro": [
      "Most foreign companies enter India through a wholly owned subsidiary — a private limited company incorporated in India whose shares are held by the foreign parent. In most sectors, 100% foreign investment is allowed under the automatic route, without prior government approval. Some sectors have caps or need approval, and investment from an entity or beneficial owner in a country that shares a land border with India needs government approval in every sector. We confirm where your business stands before anything is filed.",
      "Incorporating the company is the easy part. The foreign parent's documents must be apostilled or legalised, the share capital must come in through banking channels, shares must be allotted within 60 days of receiving the money and the allotment must be reported to the RBI. From the first year, the subsidiary's dealings with its parent — services, cost recharges, royalties and loans — fall under the transfer pricing rules. ASKN &amp; Co. LLP handles the incorporation, the FEMA reporting, the bank account, GST and tax registrations, and then the accounting, audit, <a href=\"/services/international-tax-transfer-pricing-hyderabad/\">transfer pricing</a> and annual compliance, so the parent deals with one firm in Hyderabad. NRI and OCI founders setting up their own company in India get the same end-to-end support. Read our <a href=\"/articles/gcc-setup-hyderabad-tax-compliance-checklist/\">GCC set-up and tax compliance checklist</a> and our guide to the <a href=\"/articles/private-limited-company-registration-process-documents/\">registration process and documents</a>.",
    ],
    "handle_title": "What we handle",
    "handle": [
      "Choice of entry route — subsidiary, LLP, branch, liaison or project office",
      "FDI route check — automatic route, sectoral caps and approvals",
      "Apostille and legalisation checklist for the parent's documents",
      "DSC and DIN for foreign and NRI directors",
      "SPICe+ incorporation with PAN, TAN and bank account",
      "Advice on the resident director requirement and registered office",
      "Share allotment and Form FC-GPR reporting to the RBI",
      "Annual FLA return, FEMA and ROC compliance",
      "Transfer pricing, GST, corporate tax, accounting and audit",
      "NRI and OCI investment, and overseas subsidiaries of Indian companies (ODI)",
    ],
    "steps": [
      ("Assess", "We confirm the FDI route for your sector, recommend the entity and capital structure, and share a document checklist and a fixed fee quote."),
      ("Documents", "The parent's board resolution, incorporation documents and director KYC are prepared, then apostilled or legalised and translated where needed."),
      ("Incorporate", "Name approval, the MoA and AoA and the SPICe+ application are filed with the MCA, with PAN, TAN and the bank account."),
      ("Capitalise &amp; comply", "Share capital received and allotted, FC-GPR filed with the RBI, and tax, GST, accounting and transfer pricing set up from day one."),
    ],
    "faq": [
      ("Can a foreign company own 100% of an Indian private limited company?", "Yes, in most sectors, under the automatic route and without prior government approval. Some sectors have foreign investment caps or need approval, and investment from a country that shares a land border with India always needs government approval. A private limited company needs at least two shareholders, so the parent usually holds almost all the shares and a nominee — often another group company or an individual — holds the rest."),
      ("Does an Indian subsidiary need a resident director?", "Yes. Every company must have at least one director who stayed in India for 182 days or more during the financial year. A private limited company needs at least two directors; the others can be foreign nationals or NRIs."),
      ("What documents does the foreign parent need to provide?", "Typically the parent's certificate of incorporation and constitutional documents, a board resolution approving the investment and naming an authorised signatory, and the passports and address proofs of the foreign directors and signatories. Documents issued abroad must be apostilled (in Hague Convention countries) or legalised at the Indian mission, and translated into English where needed."),
      ("How long does it take to set up a foreign subsidiary in India?", "Incorporation usually takes two to four weeks once the apostilled documents and digital signatures are ready. Getting documents apostilled abroad is often the longest step, so we share the checklist on the first day."),
      ("What RBI filings are needed after the foreign investment comes in?", "The money must come in through banking channels, shares must be allotted within 60 days of receiving it, and Form FC-GPR must be filed on the RBI's FIRMS portal within 30 days of allotment. The company also files the annual return on foreign liabilities and assets (FLA) by 15 July every year."),
      ("Can NRIs or OCI cardholders start a company in India?", "Yes. NRIs and OCI cardholders can be directors and shareholders of an Indian company. They can invest on a repatriation basis, through an NRE or FCNR account, which is treated as foreign investment, or on a non-repatriation basis, through an NRO account, which is treated like domestic investment. At least one director must be resident in India."),
      ("Can an Indian company set up a subsidiary abroad?", "Yes. An Indian company, LLP or registered partnership firm can make overseas direct investment under the automatic route if it is eligible, the foreign entity has limited liability and a bona fide business, and total financial commitment stays within the limit linked to its net worth. Form FC must be filed through the authorised dealer bank, and the Unique Identification Number allotted, before the first remittance. See our <a href=\"/articles/overseas-subsidiary-indian-company-odi-rules-form-fc/\">ODI guide</a>."),
      ("What is the Annual Performance Report for an overseas subsidiary?", "An APR must be filed through the authorised dealer bank for each foreign entity every year by 31 December, based on its audited accounts. A delayed APR can be regularised with a late submission fee of Rs 7,500, but until then the bank cannot facilitate further remittances to that entity. Read our <a href=\"/articles/odi-annual-performance-report-apr-31-december/\">APR guide</a>."),
      ("Do transfer pricing rules apply to a new subsidiary?", "Yes. Transactions between the Indian subsidiary and its foreign parent or group companies are international transactions. They must be priced at arm's length and reported every year in an accountant's transfer pricing report, with supporting documentation once the prescribed thresholds are crossed. See our <a href=\"/services/international-tax-transfer-pricing-hyderabad/\">international tax and transfer pricing</a> service."),
    ],
    "lead_form": {
      "overline": "SET UP IN INDIA",
      "heading": "Plan your India entry",
      "sub": "Send us a WhatsApp message about the parent company or your plans. A partner will usually respond within one working day with the right entry route, the documents needed and a fixed fee quote. We work with clients in any time zone by WhatsApp, email and video call.",
      "whatsapp_only": True,
      "wa_text": "Hello ASKN & Co. LLP, I would like to set up an Indian subsidiary / NRI-owned company. About the parent company / my plans: ",
      "card_title": "Message a Chartered Accountant on WhatsApp",
      "card_sub": "Tap the button, add a line about the parent company or your plans, and send. Overseas clients can message us from any country.",
      "wa_button": "WhatsApp us",
      "wa_note": "Prefer email? Write to <a href=\"mailto:office@asknca.com\">office@asknca.com</a>. We use your details only to respond to your enquiry.",
      "points": ["FDI route and structure checked before filing", "Apostille checklist for your home country", "One firm for incorporation, RBI filings, tax and transfer pricing"],
      "select_label": "What are you setting up?",
      "select_name": "setup_type",
      "options": ["Indian subsidiary of a foreign company", "Company owned by NRI / OCI founders", "Branch, liaison or project office", "Overseas subsidiary of an Indian company", "Not sure yet — need advice"],
      "service": "Foreign Subsidiary / NRI Incorporation",
      "subject": "New foreign subsidiary / NRI incorporation enquiry — asknandco.com",
      "button": "Request a call back",
      "note": "We use your details only to respond to this enquiry.",
    },
  },
  {
    "slug": "company-registration-roc-compliance-hyderabad",
    "nav": "ROC Compliance",
    "title": "ROC Compliance &amp; Company Law Services in Hyderabad | ASKN &amp; Co. LLP",
    "desc": "Annual ROC compliances for companies and LLPs in Hyderabad: AOC-4, MGT-7, LLP Form 8 &amp; 11, board and AGM records, director changes and closures, by CAs in Madhapur.",
    "h1": "ROC Compliance &amp; Company Law Services in Hyderabad",
    "lead": "Year-round compliance with the Registrar of Companies for private limited companies and LLPs — so filings are never missed and directors are never at risk.",
    "service_type": "ROC compliance and company law",
    "intro": [
      "Once a company or LLP is incorporated, compliance never stops: board meetings, the AGM, annual returns, financial statement filings, director KYC and event-based filings whenever directors, shareholding, capital or the registered office change. Late filings attract additional fees of ₹100 per day per form, and continued default can disqualify directors and lead to the company being struck off. ASKN &amp; Co. LLP runs a compliance calendar for every client and files well before the due dates.",
      "We also help companies that have fallen behind — preparing and filing pending returns, regularising past defaults and, where the business has stopped, closing the company or LLP. Starting a new business? See our <a href=\"/services/company-incorporation-hyderabad/\">company incorporation</a> service. Read our <a href=\"/articles/private-company-annual-compliance-calendar/\">annual compliance calendar</a> and <a href=\"/articles/post-incorporation-compliance-checklist/\">post-incorporation checklist</a>.",
    ],
    "handle_title": "ROC compliance services",
    "handle": [
      "Annual filings — AOC-4, MGT-7 / MGT-7A",
      "LLP annual filings — Form 8 and Form 11",
      "Board and AGM notices, minutes and statutory registers",
      "DIR-3 KYC and director appointments or resignations",
      "Share allotments, transfers and ESOP schemes",
      "Changes to registered office, capital and MoA / AoA",
      "DPT-3, MSME-1 and other periodic returns",
      "FEMA filings for foreign investment",
      "Regularising past defaults and pending filings",
      "Strike-off and closure of companies and LLPs",
    ],
    "steps": [
      ("Review", "We check the company's filing history and records and list any gaps or defaults."),
      ("Calendar", "An annual compliance calendar is set for meetings, returns and event-based filings."),
      ("Prepare", "Board and AGM documents, financial statements and forms are prepared and reviewed by a partner."),
      ("File", "Every form is filed before its due date, with confirmations kept in your records."),
    ],
    "faq": [
      ("What are the annual ROC compliances for a private limited company?", "At a minimum: board meetings through the year, the AGM, filing financial statements in AOC-4 and the annual return in MGT-7 or MGT-7A, and returns such as DPT-3 and MSME-1 where applicable, along with director KYC."),
      ("What is the due date for AOC-4 and MGT-7?", "AOC-4 is due within 30 days of the AGM and MGT-7 or MGT-7A within 60 days. For an AGM on 30 September, that is 30 October and 29 November."),
      ("What happens if annual ROC filings are late?", "Additional fees of ₹100 per day apply to each late form, and continued non-filing can lead to directors being disqualified and the company being struck off. We can also help regularise past defaults."),
      ("What are the annual filings for an LLP?", "Form 11 (annual return) and Form 8 (statement of account and solvency) every year, in addition to the income tax return and an audit where the LLP's turnover or contribution exceeds the limits."),
      ("Can you close a company or LLP that is no longer operating?", "Yes. We prepare the accounts and filings needed and apply for strike-off, after confirming there are no pending liabilities or compliance defaults that would block closure."),
    ],
  },
  {
    "slug": "accounting-bookkeeping-virtual-cfo-hyderabad",
    "nav": "Accounting &amp; Virtual CFO",
    "title": "Accounting, Bookkeeping &amp; Virtual CFO Services in Hyderabad | ASKN &amp; Co. LLP",
    "desc": "Outsourced accounting, bookkeeping, payroll, MIS reporting and virtual CFO services for startups and SMEs in Hyderabad, by Chartered Accountants in Madhapur.",
    "h1": "Accounting, Bookkeeping &amp; Virtual CFO Services in Hyderabad",
    "lead": "Clean books every month, management reports you can act on, and CFO-level guidance without a full-time CFO's cost.",
    "service_type": "Accounting, bookkeeping and virtual CFO",
    "intro": [
      "Good tax compliance and good decisions both start with accurate books. ASKN &amp; Co. LLP maintains accounts for startups, SMEs and family businesses in Hyderabad, closes them every month, and reconciles banks, receivables, payables, GST and TDS so the numbers can be relied on.",
      "Our virtual CFO service adds the layer above bookkeeping: MIS reports, budgets, cash-flow forecasts, investor and board reporting, and support with bank finance and credit proposals — drawing on our partners' experience in banking and credit advisory.",
    ],
    "handle_title": "What we take care of",
    "handle": [
      "Bookkeeping in Tally, Zoho Books, QuickBooks and other software",
      "Monthly closing and bank reconciliations",
      "MIS reports and management dashboards",
      "Payroll processing, PF, ESI and Telangana professional tax",
      "TDS deduction, payment and quarterly returns",
      "Budgets and cash-flow forecasting",
      "Investor and board reporting for startups",
      "Bank loan proposals, CMA data and credit advisory",
      "Business valuation support",
    ],
    "steps": [
      ("Understand", "We review your current books, software and reporting needs."),
      ("Clean up", "Backlogs are cleared and balances reconciled so the books start from a reliable position."),
      ("Run monthly", "A fixed monthly cycle for entries, reconciliations, payroll and statutory payments."),
      ("Advise", "Monthly MIS and a review with a partner on cash, costs and decisions ahead."),
    ],
    "faq": [
      ("What is a virtual CFO?", "A virtual CFO is an experienced finance professional who provides CFO-level services — reporting, budgeting, cash management, fund-raising and investor relations — part-time, without the cost of a full-time hire."),
      ("Can you work with our existing accounting software?", "Yes. We work in Tally, Zoho Books, QuickBooks and most cloud accounting tools, and can help you move to a better system if needed."),
      ("Do you work remotely or from our office?", "Most of our accounting work is done remotely with secure access to your records. For clients in and around Madhapur, HITEC City and Gachibowli, we also meet in person when needed."),
      ("How much do accounting services cost?", "Fees depend on the number of transactions, entities and the reports you need. We quote a fixed monthly fee after a short review of your books."),
    ],
  },
  {
    "slug": "international-tax-transfer-pricing-hyderabad",
    "nav": "International Tax",
    "title": "International Tax &amp; Transfer Pricing Advisor in Hyderabad | ASKN &amp; Co. LLP",
    "desc": "Transfer pricing documentation, Form 3CEB, Form 15CA/15CB, DTAA advisory, NRI taxation and India entry for global capability centres. Chartered Accountants in Madhapur, Hyderabad.",
    "h1": "International Tax &amp; Transfer Pricing in Hyderabad",
    "lead": "Cross-border tax advice for multinationals, global capability centres, exporters and NRIs — from transfer pricing to foreign remittances.",
    "service_type": "International taxation and transfer pricing",
    "intro": [
      "Hyderabad is home to a large and growing number of global capability centres and Indian subsidiaries of foreign groups. Their transactions with group companies — services, software development, cost recharges, royalties and loans — must be priced at arm's length and documented every year.",
      "ASKN &amp; Co. LLP prepares transfer pricing documentation and the Form 3CEB accountant's report, advises on tax treaties and withholding tax on foreign payments, issues Form 15CB certificates for remittances, and represents clients in transfer pricing assessments.",
    ],
    "handle_title": "International tax services",
    "handle": [
      "Transfer pricing documentation and benchmarking studies",
      "Form 3CEB accountant's report",
      "Transfer pricing assessments and appeals",
      "Form 15CA / 15CB for foreign remittances",
      "DTAA analysis and tax residency certificates",
      "Withholding tax on cross-border payments",
      "Permanent establishment risk reviews",
      "India entry and structuring for foreign companies and GCCs",
      "Overseas direct investment and FEMA compliance",
      "Taxation of NRIs, expatriates and returning Indians",
    ],
    "steps": [
      ("Map the transactions", "We identify every international transaction and the functions, assets and risks of each entity."),
      ("Benchmark", "Comparable companies and transactions are selected from recognised databases to set arm's length prices."),
      ("Document", "The TP study and Form 3CEB are prepared and filed on time."),
      ("Defend", "We represent you if the pricing is examined by the Transfer Pricing Officer or in appeal."),
    ],
    "faq": [
      ("Who needs a transfer pricing report in India?", "Any taxpayer that enters into international transactions with associated enterprises (and certain specified domestic transactions above the prescribed limit) must maintain transfer pricing documentation and file an accountant's report in Form 3CEB."),
      ("When is Form 15CB required?", "Form 15CB is a Chartered Accountant's certificate on the taxability of a payment to a non-resident and the correct rate of TDS. It is required for many foreign remittances above the prescribed limits, along with Form 15CA."),
      ("We are setting up a GCC in Hyderabad. Can you help?", "Yes. We advise on the entity structure, the transfer pricing model for the centre, registrations and ongoing tax, GST and company law compliance. See <a href=\"/services/foreign-subsidiary-incorporation-hyderabad/\">foreign subsidiary incorporation</a>."),
      ("How can I avoid double taxation on foreign income?", "India's tax treaties and domestic law provide relief for tax paid abroad. We review the applicable treaty and claim foreign tax credit in your return with the required Form 67."),
    ],
  },
  {
    "slug": "bank-loan-project-finance-hyderabad",
    "nav": "Bank Loans &amp; Project Finance",
    "title": "Bank Loan Assistance &amp; Project Finance in Hyderabad | ASKN &amp; Co. LLP",
    "desc": "Bank loan assistance in Hyderabad: project reports, CMA data, working capital and term loans, MSME and CGTMSE loans, renewals and banker liaison by CAs in Madhapur.",
    "h1": "Bank Loan Assistance &amp; Project Finance in Hyderabad",
    "lead": "Project reports, CMA data and loan proposals that banks can appraise quickly — prepared by Chartered Accountants with long experience in banking and credit advisory.",
    "service_type": "Bank loan assistance and project finance advisory",
    "intro": [
      "Banks and NBFCs decide on a loan from the numbers and how they are presented: audited financial statements, projections, CMA data, debt service coverage and the security offered. An incomplete or poorly prepared proposal is the most common reason for delays, reduced limits and rejections. ASKN &amp; Co. LLP prepares the project report and CMA data, structures the right mix of working capital and term finance, and presents the proposal to lenders on your behalf.",
      "Our founding partner brings more than 25 years of experience that includes banking and credit advisory. We support businesses in Hyderabad with new projects and expansions, renewal and enhancement of existing limits, and the ongoing compliance banks expect after sanction — stock statements, audited accounts and covenant reporting. The lending decision is always the bank's; our role is to make your proposal complete, accurate and bankable.",
    ],
    "handle_title": "Loan and finance support",
    "handle": [
      "Detailed project reports (DPR) for new projects and expansions",
      "CMA data and financial projections",
      "Working capital limits — cash credit, overdraft and bill discounting",
      "Term loans for machinery, buildings and expansion",
      "MSME loans and collateral-free loans under CGTMSE",
      "Loans against property and lease rental discounting",
      "Renewal and enhancement of existing limits",
      "Stock and book-debt statements and bank compliance",
      "Responses to banker and credit rating queries",
      "Restructuring and one-time settlement advisory",
    ],
    "steps": [
      ("Assess", "We review your requirement, financials, existing borrowings and security to identify the right facility and lenders."),
      ("Prepare", "Project report, CMA data, projections and a complete document set, reviewed by a partner."),
      ("Present", "We submit the proposal, attend banker meetings and answer appraisal queries until sanction."),
      ("Comply", "After sanction, we help with documentation, stock statements, renewals and covenant reporting."),
    ],
    "faq": [
      ("What documents do banks need for a business loan?", "Usually two to three years of audited financial statements and income tax returns, GST returns, bank statements, KYC of the business and promoters, projections and CMA data, and documents of the property offered as security. MSMEs should also have Udyam registration."),
      ("What is CMA data for a bank loan?", "CMA (Credit Monitoring Arrangement) data is the standard format banks use to assess loans. It presents past and projected operating statements and balance sheets, fund flow and key ratios such as the current ratio and debt service coverage ratio."),
      ("Can an MSME get a business loan without collateral?", "Yes. Eligible micro and small enterprises can obtain collateral-free loans covered by a guarantee under the CGTMSE scheme, up to the scheme limit, subject to the bank's appraisal."),
      ("How long does a bank take to sanction a business loan?", "It depends on the lender and the size of the loan. A complete, well-prepared proposal with CMA data and documents ready is the single biggest factor in reducing the time to sanction."),
      ("Do you guarantee that the loan will be approved?", "No. The lending decision rests with the bank or NBFC. We prepare a complete and accurate proposal, present it professionally and resolve the lender's queries, which improves the chances and the speed of sanction."),
    ],
  },
  {
    "slug": "government-subsidies-incentives-hyderabad",
    "nav": "Subsidies &amp; Incentives",
    "title": "Government Subsidies &amp; Incentives Consultant in Hyderabad | ASKN &amp; Co. LLP",
    "desc": "Help with Telangana and central government subsidies in Hyderabad: industrial incentives, PMEGP, CGTMSE, Stand-Up India and MSME schemes — eligibility, applications, claims.",
    "h1": "Government Subsidies &amp; Incentives for Businesses in Hyderabad",
    "lead": "Identifying the Telangana and central government incentives your project qualifies for, and preparing the applications and claims to receive them.",
    "service_type": "Government subsidy and incentive advisory",
    "intro": [
      "New and expanding enterprises in Telangana can qualify for significant incentives under the state's industrial policy — such as investment subsidy, interest subsidy, power cost reimbursement, reimbursement of stamp duty and land conversion charges, and SGST reimbursement — with enhanced benefits for micro and small enterprises and for SC/ST and women entrepreneurs. Central schemes such as PMEGP, CGTMSE and Stand-Up India add credit-linked subsidies and collateral-free finance.",
      "These benefits are frequently lost not because a business is ineligible, but because registrations were not taken before investment, project costs were not documented in the required form, or claims were not filed within the prescribed time after commencement of production. ASKN &amp; Co. LLP reviews eligibility before you invest, plans the project to meet scheme conditions, prepares the applications and Chartered Accountant certificates, and follows up until the incentive is released.",
    ],
    "handle_title": "Subsidy and incentive services",
    "handle": [
      "Eligibility review under Telangana industrial incentive schemes",
      "Applications through the state single-window system (TS-iPASS / TG-iPASS)",
      "Investment subsidy, interest subsidy and power cost reimbursement claims",
      "Stamp duty and land conversion charge reimbursement claims",
      "SGST reimbursement claims",
      "Incentives for SC/ST and women entrepreneurs",
      "PMEGP project proposals and margin money subsidy",
      "CGTMSE and Stand-Up India loan support",
      "Udyam (MSME) registration and Startup India (DPIIT) recognition",
      "Chartered Accountant certificates for incentive claims",
    ],
    "steps": [
      ("Check eligibility", "Before you invest, we identify the schemes that apply to your sector, size, location and category."),
      ("Plan the project", "Costs, timelines and documentation are planned to meet each scheme's conditions."),
      ("Apply", "Registrations, applications, project reports and CA certificates are prepared and filed."),
      ("Claim and follow up", "Claims are filed within the prescribed time and followed up through inspections to release."),
    ],
    "faq": [
      ("What subsidies are available for new industries in Telangana?", "Telangana's industrial incentive schemes offer benefits such as investment subsidy, interest subsidy, power cost reimbursement, reimbursement of stamp duty and land conversion charges, and SGST reimbursement. Micro and small enterprises and SC/ST and women entrepreneurs receive higher benefits. Rates and conditions depend on the scheme in force, the size and sector of the enterprise and its location."),
      ("What is the PMEGP subsidy?", "PMEGP is a central government credit-linked subsidy scheme for setting up new micro enterprises. A margin money subsidy of 15% to 35% of the project cost is available, depending on the location and the entrepreneur's category, on a loan sanctioned by a bank."),
      ("Is Udyam registration required to claim MSME benefits?", "Yes. Udyam registration is the basis for most MSME schemes and protections, including priority-sector lending and protection against delayed payments. Registration is online and free."),
      ("When should I apply for a government subsidy?", "Before you invest. Many schemes require registration or approval before the project starts, and claims must usually be filed within a prescribed period after commercial production begins. Late claims are often rejected."),
      ("Do you guarantee that the subsidy will be sanctioned?", "No. Sanction is decided by the government department under the scheme's conditions. We make sure eligibility is established, the application and claims are complete and on time, and queries are answered promptly."),
    ],
  },
]

ICON_WA = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="18" height="18" aria-hidden="true"><path d="M21 11.5a8.38 8.38 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.38 8.38 0 0 1-3.8-.9L3 21l1.9-5.7a8.38 8.38 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.38 8.38 0 0 1 3.8-.9h.5a8.48 8.48 0 0 1 8 8v.5z"/></svg>'
ICON_PHONE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="18" height="18" aria-hidden="true"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.13.96.36 1.9.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.91.34 1.85.57 2.81.7A2 2 0 0 1 22 16.92z"/></svg>'


FASTDS_EXTRA = """
  <!-- ═══════════════ FAST-DS DETAIL ═══════════════ -->
  <section class="section section--light fastds-detail">
    <div class="container">
      <div class="article-body">
        <h2 class="section-title">FAST-DS 2026 at a glance</h2>
        <div class="brand-rule"></div>
        <div class="table-wrap"><table>
          <thead><tr><th scope="col"></th><th scope="col">Route 1: undisclosed foreign asset or income</th><th scope="col">Route 2: asset reported late, money already taxed</th></tr></thead>
          <tbody>
            <tr><th scope="row">Who it suits</th><td>Foreign income never taxed in India, or an asset whose source cannot be explained</td><td>Asset bought from income already taxed in India, or earned abroad while non-resident, but not shown in Schedule FA</td></tr>
            <tr><th scope="row">Ceiling</th><td>Asset value plus income up to ₹1 crore in total</td><td>Asset value up to ₹5 crore in total</td></tr>
            <tr><th scope="row">What you pay</th><td>30% tax plus an equal additional amount: 60% in all</td><td>A fixed fee of ₹1 lakh</td></tr>
            <tr><th scope="row">Immunity</th><td>Tax, penalty and prosecution under the Black Money Act</td><td>Penalty and prosecution under the Black Money Act</td></tr>
          </tbody>
        </table></div>
        <p>The ceilings are cut-offs, not slabs. Above them the scheme is not available. Not sure which route fits? Try our <a href="/fast-ds-estimator/">FAST-DS estimator</a> or <a href="#enquire">ask a Chartered Accountant</a>.</p>

        <h2 class="section-title">Key dates</h2>
        <div class="brand-rule"></div>
        <div class="table-wrap"><table>
          <thead><tr><th scope="col">What</th><th scope="col">When</th></tr></thead>
          <tbody>
            <tr><th scope="row">Scheme came into force</th><td>16 August 2026</td></tr>
            <tr><th scope="row">Last date to file Form 1</th><td>31 January 2027 (extended from 31 December 2026)</td></tr>
            <tr><th scope="row">Valuation date for assets</th><td>31 March 2026</td></tr>
            <tr><th scope="row">Form 2 (order stating the amount)</th><td>Within one month from the end of the month in which you file Form 1</td></tr>
            <tr><th scope="row">Payment (challan ITNS 289)</th><td>Within two months from the end of the month of Form 2; a further two months with interest at 1% a month</td></tr>
            <tr><th scope="row">Forms 3 and 4</th><td>Form 3 is your intimation of payment; Form 4 is the department's certificate</td></tr>
          </tbody>
        </table></div>

        <h2 class="section-title">Documents we ask for</h2>
        <div class="brand-rule"></div>
        <ul class="check-list">
          <li>PAN, Aadhaar and your income tax e-filing login (or guidance to share access)</li>
          <li>Past income tax returns and computations for the years involved</li>
          <li>Foreign bank statements from the date the account was opened up to 31 March 2026 (deposits matter, not just the balance)</li>
          <li>Brokerage and RSU or ESOP statements, with vesting and exercise records</li>
          <li>401(k), pension or other retirement account statements</li>
          <li>For property abroad: the purchase deed and a valuation report as on 31 March 2026</li>
          <li>Foreign income records, such as salary slips, W-2, Form 1042-S or tax returns filed abroad</li>
        </ul>
        <p>Foreign statements take time to download, so start collecting them now. Our <a href="/articles/fast-ds-2026-documents-checklist-foreign-assets/">full documents checklist</a> lists what is needed for each type of asset.</p>

        <h2 class="section-title">Start with a free eligibility check</h2>
        <div class="brand-rule"></div>
        <p>ASKN &amp; Co. LLP has handled <strong>60+ FAST-DS cases</strong>, from eligibility checks and valuation to Form 1 filing, for residents, returning NRIs and technology employees with foreign shares.</p>
        <p>Send us a short note on what you hold abroad, by <a href="https://wa.me/919849541701?text=Hello%20ASKN%20%26%20Co.%20LLP%2C%20I%20need%20a%20free%20FAST-DS%20eligibility%20check.%20What%20I%20hold%20abroad%3A%20" target="_blank" rel="noopener">WhatsApp</a> or <a href="tel:+919849541701">phone</a>. A Chartered Accountant will tell you whether the scheme applies and which route fits, before you decide anything.</p>
        <p><strong>Our office:</strong> C1, Spaces &amp; More Business Park, Plot 27, Shilpi Enclave, Durgam Cheruvu, Inorbit Mall Road, Madhapur, Hyderabad 500081. Open Monday to Saturday, 10:00 to 19:00.</p>

        <h2 class="section-title">FAST-DS guides from our team</h2>
        <div class="brand-rule"></div>
        <ul>
          <li><a href="/articles/fast-ds-2026-foreign-assets-income-disclosure-scheme/">FAST-DS 2026 explained: last date, extension, Form 1, routes and valuation</a></li>
          <li><a href="/articles/fast-ds-2026-form-1-how-to-file-step-by-step/">How to file Form 1, step by step, and what happens after</a></li>
          <li><a href="/articles/fast-ds-2026-tax-calculation-examples/">What FAST-DS will cost: worked examples</a></li>
          <li><a href="/articles/fast-ds-2026-rsu-esop-employees-hyderabad/">FAST-DS for IT employees with RSUs and ESOPs</a></li>
          <li><a href="/articles/fast-ds-2026-returning-nri-foreign-assets/">FAST-DS for returning NRIs</a></li>
          <li><a href="/articles/fast-ds-2026-last-date-missed-consequences/">What happens if you miss the last date</a></li>
          <li><a href="/articles/fast-ds-email-income-tax-department-foreign-assets-ais/">Got a FAST-DS email from the Income Tax Department?</a></li>
        </ul>
      </div>
    </div>
  </section>
"""

FOREIGNSUB_EXTRA = """
  <!-- ═══════════════ OVERSEAS SUBSIDIARY (ODI) ═══════════════ -->
  <section class="section section--light fastds-detail">
    <div class="container">
      <div class="article-body">
        <h2 class="section-title">Setting up a subsidiary abroad from India (ODI)</h2>
        <div class="brand-rule"></div>
        <p>Indian companies, LLPs and founders who set up a US, UAE, Singapore or UK subsidiary are making <strong>overseas direct investment (ODI)</strong> under FEMA. Most cases go through the automatic route, but the filing order matters: <strong>Form FC and the UIN come before the first remittance</strong>, share certificate evidence follows within six months, and an <strong>Annual Performance Report is due every 31 December</strong>.</p>
        <div class="table-wrap"><table>
          <thead><tr><th scope="col">Stage</th><th scope="col">What happens</th></tr></thead>
          <tbody>
            <tr><th scope="row">Before investing</th><td>Check eligibility, permitted activity, the financial commitment limit linked to net worth and the limited-liability structure of the foreign entity</td></tr>
            <tr><th scope="row">At investment</th><td>Form FC through your authorised dealer bank, UIN allotted, remittance by banking channel</td></tr>
            <tr><th scope="row">Within six months</th><td>Share certificate or equivalent evidence of investment to the bank</td></tr>
            <tr><th scope="row">Every year</th><td>APR by 31 December, FLA return by 15 July, transfer pricing report, Schedule FA and Form 67 in the tax return</td></tr>
          </tbody>
        </table></div>
        <h3>Guides for Indian companies investing abroad</h3>
        <ul>
          <li><a href="/articles/overseas-subsidiary-indian-company-odi-rules-form-fc/">Setting up an overseas subsidiary from India: ODI rules, Form FC and limits</a></li>
          <li><a href="/articles/us-subsidiary-indian-company-delaware-odi-tax/">US (Delaware) subsidiary for an Indian company: ODI and tax</a></li>
          <li><a href="/articles/uae-subsidiary-indian-company-odi-tax-setup/">UAE (Dubai) subsidiary for an Indian company: ODI and tax</a></li>
          <li><a href="/articles/odi-annual-performance-report-apr-31-december/">ODI Annual Performance Report (APR): due 31 December</a></li>
          <li><a href="/articles/foreign-company-subsidiary-india-setup/">The other direction: how a foreign company sets up a subsidiary in India</a></li>
        </ul>
      </div>
    </div>
  </section>
"""

APPEALS_EXTRA = """
  <!-- ═══════════════ APPEAL TIME LIMITS ═══════════════ -->
  <section class="section section--light fastds-detail">
    <div class="container">
      <div class="article-body">
        <h2 class="section-title">Income tax appeal time limits at a glance</h2>
        <div class="brand-rule"></div>
        <div class="table-wrap"><table>
          <thead><tr><th scope="col">Stage</th><th scope="col">Form</th><th scope="col">Time limit</th></tr></thead>
          <tbody>
            <tr><th scope="row">Appeal to the CIT(A) / NFAC against an assessment or penalty order</th><td>Form 35</td><td>30 days from service of the order or notice of demand</td></tr>
            <tr><th scope="row">Appeal to the ITAT against the CIT(A) order</th><td>Form 36</td><td>60 days from receipt of the order</td></tr>
            <tr><th scope="row">Cross-objections when the department appeals to the ITAT</th><td>Form 36A</td><td>30 days from notice of the appeal</td></tr>
            <tr><th scope="row">Appeal to the High Court against the ITAT order</th><td>Section 260A appeal</td><td>120 days, on a substantial question of law</td></tr>
          </tbody>
        </table></div>
        <p>Late appeals need an application for condonation of delay showing sufficient cause, which is not automatic. The limits above follow the Income-tax Act, 1961, which governs assessment years up to 2025-26. Received an order? Send it to us on WhatsApp with the date you received it.</p>
        <h3>Guides to each stage of an income tax appeal</h3>
        <ul>
          <li><a href="/articles/income-tax-assessment-order-appeal-guide/">Received an assessment order? Your options and how an appeal works</a></li>
          <li><a href="/articles/income-tax-appeal-cit-appeals-form-35-time-limit-fee/">How to file an appeal before the CIT(A): Form 35, time limit and fee</a></li>
          <li><a href="/articles/stay-of-income-tax-demand-appeal-pending-section-220-6/">Stay of demand while the appeal is pending: the 20% payment</a></li>
          <li><a href="/articles/itat-appeal-form-36-time-limit-fee-hyderabad/">ITAT appeal (Form 36): time limit, fee, stay and ITAT Hyderabad</a></li>
          <li><a href="/articles/penalty-notice-section-270a-under-reporting-misreporting/">Penalty under section 270A and how to appeal it</a></li>
          <li><a href="/articles/section-148-reassessment-notice/">Reassessment notice under section 148</a></li>
        </ul>
      </div>
    </div>
  </section>
"""

def plain(s):
    """Strip tags and decode the few entities we use, for JSON-LD and meta text."""
    s = re.sub(r"<[^>]+>", "", s)
    return s.replace("&amp;", "&")


def nav():
    return """  <nav id="navbar">
    <div class="nav-inner container">
      <a href="/" class="nav-logo" aria-label="ASKN and Co LLP - Home">ASKN &amp; Co. LLP</a>
      <ul class="nav-links" id="navLinks">
        <li><a href="/#about">About</a></li>
        <li><a href="/#services">Services</a></li>
        <li><a href="/#litigation">Litigation</a></li>
        <li><a href="/articles/">Journal</a></li>
        <li><a href="/#team">Team</a></li>
        <li><a href="/#contact">Contact</a></li>
      </ul>
      <a href="/#contact" class="btn nav-cta">Book Free Consultation</a>
      <button class="nav-toggle" id="navToggle" aria-label="Toggle menu" aria-expanded="false">
        <span></span><span></span><span></span>
      </button>
    </div>
  </nav>"""


def footer():
    links = "".join(f'<li><a href="/services/{s["slug"]}/">{s["nav"]}</a></li>' for s in SERVICES)
    return f"""  <footer class="footer">
    <div class="container footer-grid">
      <div class="footer-brand">
        <a href="/" class="nav-logo">ASKN &amp; Co.</a>
        <p class="footer-sub-logo">CHARTERED ACCOUNTANTS LLP</p>
        <p class="footer-tagline">Precision. Perspective. Performance.</p>
        <address class="footer-nap">{ADDRESS_HTML}<br><a href="tel:{PHONE_1_TEL}">{PHONE_1}</a> &middot; <a href="mailto:{EMAIL}">{EMAIL}</a></address>
      </div>
      <div class="footer-col footer-col--wide">
        <h4>SERVICES</h4>
        <ul>{links}</ul>
      </div>
      <div class="footer-col">
        <h4>COMPANY</h4>
        <ul><li><a href="/#about">About Us</a></li><li><a href="/#team">Our Team</a></li><li><a href="/articles/">Articles</a></li><li><a href="/#simulator">Tax Calculator</a></li><li><a href="/#contact">Contact</a></li></ul>
      </div>
    </div>
    <div class="container footer-bottom">
      <p>&copy; <span id="copyrightYear">2026</span> ASKN &amp; Co. LLP. All rights reserved.</p>
      <p class="footer-disclaimer">This website is for informational purposes only and does not constitute professional advice.</p>
    </div>
  </footer>"""


def schema(s):
    url = f"{BASE}/services/{s['slug']}/"
    firm = {
        "@type": ["AccountingService", "ProfessionalService"],
        "@id": f"{BASE}/#firm",
        "name": "ASKN & Co. LLP",
        "url": f"{BASE}/",
        "telephone": "+91-98495-41701",
        "image": f"{BASE}/og-image.png",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "C1, Spaces & More Business Park @ Madhapur # 2, Plot # 27, Shilpi Enclave, Durgam Cheruvu, Inorbit Mall Rd, Madhapur",
            "addressLocality": "Hyderabad", "addressRegion": "Telangana",
            "postalCode": "500081", "addressCountry": "IN",
        },
    }
    graph = [
        {
            "@type": "Service",
            "@id": f"{url}#service",
            "name": plain(s["h1"]),
            "serviceType": s["service_type"],
            "description": plain(s["desc"]),
            "url": url,
            "provider": firm,
            "areaServed": [{"@type": "City", "name": "Hyderabad"}] + [{"@type": "Place", "name": a} for a in AREAS[:8]] + [{"@type": "Country", "name": "India"}],
            **({"offers": {"@type": "Offer", "price": str(s["price"]["value"]), "priceCurrency": "INR",
                           "description": plain(s["price"]["label"] + " " + s["price"]["amount"]),
                           "priceSpecification": {"@type": "PriceSpecification", "minPrice": s["price"]["value"], "priceCurrency": "INR"}}}
               if s.get("price") else {}),
            "hasOfferCatalog": {
                "@type": "OfferCatalog", "name": plain(s["handle_title"]),
                "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": plain(h)}} for h in s["handle"]],
            },
        },
        {
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{BASE}/"},
                {"@type": "ListItem", "position": 2, "name": "Services", "item": f"{BASE}/#services"},
                {"@type": "ListItem", "position": 3, "name": plain(s["nav"]), "item": url},
            ],
        },
        {
            "@type": "FAQPage",
            "mainEntity": [
                {"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}}
                for q, a in s["faq"]
            ],
        },
    ]
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, indent=2, ensure_ascii=False)


def lead_section(s):
    """Short call-back form placed high on the page; posts to the same Formspree form as the homepage."""
    f = s["lead_form"]
    url = f"{BASE}/services/{s['slug']}/"
    points = "".join(f"<li>{x}</li>" for x in f["points"])
    if f.get("whatsapp_only"):
        wa = f"https://wa.me/919849541701?text={quote(f['wa_text'])}"
        return f"""
  <!-- ═══════════════ ENQUIRY (WhatsApp) ═══════════════ -->
  <section class="section section--light" id="enquire">
    <div class="container lead-layout">
      <div class="lead-text">
        <p class="section-overline">{f["overline"]}</p>
        <h2 class="section-title">{f["heading"]}</h2>
        <div class="brand-rule"></div>
        <p>{f["sub"]}</p>
        <ul class="check-list">{points}</ul>
      </div>
      <div class="lead-card wa-card">
        <h3>{f["card_title"]}</h3>
        <p>{f["card_sub"]}</p>
        <a href="{wa}" target="_blank" rel="noopener" class="btn btn-brand btn-icon wa-card-btn">{ICON_WA} {f["wa_button"]}</a>
        <a href="tel:{PHONE_1_TEL}" class="btn btn-outline-brand btn-icon">{ICON_PHONE} Call {PHONE_1}</a>
        <p class="lead-note">{f["wa_note"]}</p>
      </div>
    </div>
  </section>
"""
    options = "".join(f"<option>{o}</option>" for o in f["options"])
    return f"""
  <!-- ═══════════════ ENQUIRY ═══════════════ -->
  <section class="section section--light" id="enquire">
    <div class="container lead-layout">
      <div class="lead-text">
        <p class="section-overline">{f["overline"]}</p>
        <h2 class="section-title">{f["heading"]}</h2>
        <div class="brand-rule"></div>
        <p>{f["sub"]}</p>
        <ul class="check-list">{points}</ul>
      </div>
      <form id="contactForm" class="grid-form lead-card" action="https://formspree.io/f/xdoqbnpa" method="POST">
        <input type="hidden" name="service" value="{f["service"]}">
        <input type="hidden" name="_subject" value="{f["subject"]}">
        <input type="hidden" name="page" value="{url}">
        <div class="field"><label for="lName">Full name *</label><input type="text" id="lName" name="name" autocomplete="name" required></div>
        <div class="field"><label for="lPhone">Phone / WhatsApp *</label><input type="tel" id="lPhone" name="phone" autocomplete="tel" required></div>
        <div class="field full-span"><label for="lEmail">Email</label><input type="email" id="lEmail" name="email" autocomplete="email"></div>
        <div class="field full-span"><label for="lType">{f["select_label"]}</label><select id="lType" name="{f["select_name"]}"><option value="">Select...</option>{options}</select></div>
        <div class="field full-span"><label for="lMsg">{f.get("msg_label", "Tell us briefly about your business")}</label><textarea id="lMsg" name="message" rows="3"></textarea></div>
        <div class="full-span"><button type="submit" class="btn btn-brand">{f["button"]}</button><p class="lead-note">{f["note"]}</p></div>
      </form>
    </div>
  </section>
"""


def page(s):
    url = f"{BASE}/services/{s['slug']}/"
    og_title = s["title"].split(" | ")[0]
    intro = "\n".join(f"          <p>{p}</p>" for p in s["intro"])
    handle = "\n".join(f"          <li>{h}</li>" for h in s["handle"])
    steps = "\n".join(
        f'        <article class="svc-card"><div class="step-tag">{i:02d}</div><h3>{t}</h3><p>{d}</p></article>'
        for i, (t, d) in enumerate(s["steps"], 1))
    faq = "\n".join(
        f'        <details class="faq-item"><summary>{q}</summary><p>{a}</p></details>' for q, a in s["faq"])
    related = "\n".join(
        f'        <a class="related-link" href="/services/{o["slug"]}/">{o["nav"]} <span aria-hidden="true">&rarr;</span></a>'
        for o in SERVICES if o is not s)
    areas = ", ".join(AREAS)
    wa_text = (quote(s["wa_message"]) if s.get("wa_message") else
               "Hello%20ASKN%20%26%20Co.%20LLP%2C%20I%20need%20help%20with%20" + re.sub(r"\s+", "%20", plain(s["nav"]).replace("&", "and")) + ".")
    form = s.get("lead_form")
    if form and form.get("whatsapp_only"):
        wa_hero = quote(form["wa_text"])
        hero_ctas = (f'<a href="https://wa.me/919849541701?text={wa_hero}" target="_blank" rel="noopener" class="btn btn-brand btn-icon">{ICON_WA} {form["wa_button"]}</a>\n'
                     f'        <a href="tel:{PHONE_1_TEL}" class="btn btn-outline-white btn-icon">{ICON_PHONE} Call {PHONE_1}</a>')
    elif form:
        hero_ctas = (f'<a href="#enquire" class="btn btn-brand">{form["button"]}</a>\n'
                     f'        <a href="tel:{PHONE_1_TEL}" class="btn btn-outline-white btn-icon">{ICON_PHONE} Call {PHONE_1}</a>\n'
                     f'        <a href="https://wa.me/919849541701?text={wa_text}" target="_blank" rel="noopener" class="btn btn-outline-white btn-icon">{ICON_WA} WhatsApp Us</a>')
    else:
        hero_ctas = (f'<a href="tel:{PHONE_1_TEL}" class="btn btn-brand btn-icon">{ICON_PHONE} Call {PHONE_1}</a>\n'
                     f'        <a href="https://wa.me/919849541701?text={wa_text}" target="_blank" rel="noopener" class="btn btn-outline-white btn-icon">{ICON_WA} WhatsApp Us</a>')
    enquire_href = "#enquire" if form else "/#contact"
    pr = s.get("price")
    price_tag = (f'\n      <p class="price-tag">{pr["label"]} <strong>{pr["amount"]}</strong> <span>· {pr["note"]}</span></p>' if pr else "")
    if s.get("hero_note"):
        price_tag += f'\n      <p class="price-tag price-tag--deadline">{s["hero_note"]}</p>'

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{s["title"]}</title>
  <meta name="description" content="{s["desc"]}">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <meta name="theme-color" content="#1e4078">
  <meta name="geo.region" content="IN-TG">
  <meta name="geo.placename" content="Madhapur, Hyderabad">
  <link rel="canonical" href="{url}">

  <meta property="og:type" content="website">
  <meta property="og:locale" content="en_IN">
  <meta property="og:site_name" content="ASKN &amp; Co. LLP">
  <meta property="og:url" content="{url}">
  <meta property="og:title" content="{og_title}">
  <meta property="og:description" content="{s["desc"]}">
  <meta property="og:image" content="{BASE}/og-image.png">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{og_title}">
  <meta name="twitter:description" content="{s["desc"]}">
  <meta name="twitter:image" content="{BASE}/og-image.png">

  <!-- Google Analytics (GA4) -->
  <script async src="https://www.googletagmanager.com/gtag/js?id=G-3B6NZ2B776"></script>
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){{dataLayer.push(arguments);}}
    gtag('js', new Date());
    gtag('config', 'G-3B6NZ2B776');
  </script>

  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,400;1,600&family=DM+Sans:wght@300;400;500;600&display=swap" rel="stylesheet">
  <link rel="icon" href="/favicon.ico" sizes="48x48">
  <link rel="icon" type="image/png" href="/icon-192.png" sizes="192x192">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <link rel="stylesheet" href="/src/styles.css">

  <script type="application/ld+json">
{schema(s)}
  </script>
</head>
<body>

{nav()}

  <!-- ═══════════════ PAGE HERO ═══════════════ -->
  <header class="page-hero">
    <div class="hero-grid"></div>
    <div class="container page-hero-body">
      <nav class="breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a> <span aria-hidden="true">/</span> <a href="/#services">Services</a> <span aria-hidden="true">/</span> <span aria-current="page">{s["nav"]}</span></nav>
      <h1 class="page-hero-title">{s["h1"]}</h1>
      <p class="hero-sub">{s["lead"]}</p>{price_tag}
      <div class="hero-ctas">
        {hero_ctas}
      </div>
    </div>
  </header>

  <!-- ═══════════════ OVERVIEW ═══════════════ -->
  <section class="section section--white">
    <div class="container prose-layout">
      <div class="prose">
        <h2 class="section-title">How ASKN &amp; Co. LLP helps</h2>
        <div class="brand-rule"></div>
{intro}
      </div>
      <aside class="check-box">
        <h3>{s["handle_title"]}</h3>
        <ul class="check-list">
{handle}
        </ul>
      </aside>
    </div>
  </section>
{FASTDS_EXTRA if s["slug"].startswith("fast-ds-2026") else ""}
{FOREIGNSUB_EXTRA if s["slug"] == "foreign-subsidiary-incorporation-hyderabad" else ""}
{APPEALS_EXTRA if s["slug"] == "income-tax-appeals-litigation-hyderabad" else ""}
{lead_section(s) if form else ""}
  <!-- ═══════════════ PROCESS ═══════════════ -->
  <section class="section section--light">
    <div class="container">
      <div class="section-head center">
        <p class="section-overline">OUR APPROACH</p>
        <h2 class="section-title">How we work</h2>
        <div class="brand-rule brand-rule--center"></div>
      </div>
      <div class="svc-grid svc-grid--4">
{steps}
      </div>
    </div>
  </section>

  <!-- ═══════════════ FAQ ═══════════════ -->
  <section class="section section--white">
    <div class="container faq-wrap">
      <div class="section-head center">
        <p class="section-overline">FAQ</p>
        <h2 class="section-title">Frequently asked questions</h2>
        <div class="brand-rule brand-rule--center"></div>
      </div>
      <div class="faq-list">
{faq}
      </div>
    </div>
  </section>

  <!-- RELATED-ARTICLES:START --><!-- RELATED-ARTICLES:END -->

  <!-- ═══════════════ RELATED + AREAS ═══════════════ -->
  <section class="section section--light">
    <div class="container">
      <div class="section-head center">
        <h2 class="section-title">Other services</h2>
        <div class="brand-rule brand-rule--center"></div>
      </div>
      <div class="related-grid">
{related}
      </div>
      <p class="areas-note"><strong>Chartered Accountants in Madhapur, Hyderabad</strong>, serving clients in {areas} and across India.</p>
    </div>
  </section>

  <!-- ═══════════════ CTA ═══════════════ -->
  <section class="section section--navy cta-band">
    <div class="container center">
      <h2 class="section-title">Speak to a partner today</h2>
      <p class="lit-sub">Share your notice, order or requirement and we will tell you what it involves and the next steps.</p>
      <div class="hero-ctas" style="margin-top:2rem">
        <a href="tel:{PHONE_1_TEL}" class="btn btn-brand btn-icon">{ICON_PHONE} {PHONE_1}</a>
        <a href="{enquire_href}" class="btn btn-outline-white">Send an Enquiry</a>
      </div>
    </div>
  </section>

{footer()}

  <a href="https://wa.me/919849541701?text={wa_text}" target="_blank" rel="noopener" class="wa-float" aria-label="Chat on WhatsApp">
    <span class="wa-tooltip">Chat with us</span>
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="28" height="28" fill="white"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 0 1-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 0 1-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 0 1 2.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0 0 12.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 0 0 5.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 0 0-3.48-8.413Z"/></svg>
  </a>

  <script src="/src/app.js"></script>
</body>
</html>
"""


for s in SERVICES:
    out = SITE / "services" / s["slug"] / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page(s), encoding="utf-8", newline="\n")
    print("wrote", out.relative_to(SITE))

