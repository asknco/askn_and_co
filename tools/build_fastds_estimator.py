"""Builds /fast-ds-estimator/index.html: a static FAST-DS 2026 route and cost estimator.
Run after build_articles.py:  py -B tools/build_fastds_estimator.py"""
import importlib.util, json, sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent
spec = importlib.util.spec_from_file_location("build_articles", TOOLS / "build_articles.py")
ba = importlib.util.module_from_spec(spec); spec.loader.exec_module(ba)

URL = f"{ba.BASE}/fast-ds-estimator/"
TITLE = "FAST-DS 2026 Estimator: Which Route Fits and What It Costs"
DESC = "Free FAST-DS 2026 estimator: enter what you hold abroad to see the likely route, the amount payable and whether the scheme applies. Last date 31 January 2027."

FAQ = [
    ("Is this estimator financial or tax advice?", "No. It gives an indicative result from the rules summarised on this page. The route and amount depend on your residential status, the source of funds, how the assets are valued under the scheme and your past returns. Have a Chartered Accountant confirm before you file."),
    ("How is the 60% worked out?", "Under Route 1 the tax is 30% of the declared value plus an equal additional amount, which is 60% in all. The declared value is the asset value plus the income declared, up to ₹1 crore in total."),
    ("How is a foreign bank account valued?", "At the total of all deposits made into the account since it was opened, up to 31 March 2026, not the balance on that date. Re-deposits of money withdrawn from the same account are not counted again."),
    ("What is the last date for FAST-DS 2026?", "31 January 2027 for filing Form 1, extended by the CBDT from 31 January 2027. Foreign statements and valuations take time to collect, so start now."),
]

schema = {
    "@context": "https://schema.org",
    "@graph": [
        {"@type": "WebPage", "@id": URL + "#page", "url": URL, "name": TITLE, "description": DESC,
         "isPartOf": {"@id": ba.BASE + "/#website"}, "about": "FAST-DS 2026 foreign asset disclosure scheme",
         "publisher": {"@id": ba.BASE + "/#firm"}, "inLanguage": "en-IN"},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": ba.BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": "FAST-DS 2026 Estimator", "item": URL}]},
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
    ],
}

faq_html = "\n".join(f'        <details class="faq-item"><summary>{ba.esc(q)}</summary><p>{ba.esc(a)}</p></details>' for q, a in FAQ)

BODY = """
  <header class="page-hero">
    <div class="hero-grid"></div>
    <div class="container page-hero-body">
      <nav class="breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a> <span aria-hidden="true">/</span> <span aria-current="page">FAST-DS 2026 Estimator</span></nav>
      <h1 class="page-hero-title">FAST-DS 2026 Estimator: which route fits and what will it cost?</h1>
      <p class="hero-sub">Answer five quick questions about what you hold abroad. You get the likely route, the amount payable and what to do next. Declarations close on <strong>31 January 2027</strong> <span data-countdown="2027-01-31T23:59:59+05:30"></span></p>
    </div>
  </header>

  <section class="section section--white">
    <div class="container">
      <div class="article-body">
        <form class="est-form" id="estForm" onsubmit="return false">
          <label>1. Your residential status in the year you acquired the asset or earned the income
            <select id="q_status">
              <option value="resident">I was resident in India</option>
              <option value="nr">I was non-resident throughout</option>
            </select></label>
          <label>2. Is the asset or income already shown in your Indian returns (Schedule FA / FSI)?
            <select id="q_reported">
              <option value="no">No, not shown</option>
              <option value="yes">Yes, everything is shown</option>
            </select></label>
          <label>3. Where did the money for the asset come from?
            <select id="q_source">
              <option value="taxed">Income already taxed in India</option>
              <option value="nr_income">Income earned abroad while I was non-resident</option>
              <option value="untaxed">Foreign income never taxed in India, or the source cannot be explained</option>
            </select></label>
          <label>4. Total value of foreign assets (in ₹ lakh)
            <input type="number" id="q_assets" min="0" step="any" value="25" inputmode="decimal">
            <small>Use scheme values: bank accounts at total deposits since opening; shares at the average of the day's high and low on 31 March 2026.</small></label>
          <label>5. Foreign income not offered to tax in India (in ₹ lakh)
            <input type="number" id="q_income" min="0" step="any" value="0" inputmode="decimal">
            <small>Interest, dividends, gains or salary abroad that never appeared in an Indian return. Enter 0 if none.</small></label>
        </form>

        <div class="est-result" id="estResult" role="status" aria-live="polite"></div>
        <p class="est-note">This is an indicative estimate, not tax advice. The final route and amount depend on your facts and on valuation under the scheme rules.</p>

        <h2 class="section-title">Need it confirmed?</h2>
        <div class="brand-rule"></div>
        <p>Share the result with a Chartered Accountant at ASKN &amp; Co. LLP, Madhapur, Hyderabad. We confirm the route, value the assets and file Form 1 for you.</p>
        <div class="est-cta">
          <a id="estWa" href="https://wa.me/919849541701" target="_blank" rel="noopener" class="btn btn-brand btn-icon est-wa">WA_ICON Send this to a CA on WhatsApp</a>
          <a href="tel:+919849541701" class="btn btn-outline-brand btn-icon">PHONE_ICON Call +91 98495 41701</a>
        </div>
        <p>Read the full guide: <a href="/articles/fast-ds-2026-foreign-assets-income-disclosure-scheme/">FAST-DS 2026 explained</a> or see our <a href="/services/fast-ds-2026-foreign-asset-disclosure-hyderabad/">FAST-DS service page</a>.</p>
      </div>
    </div>
  </section>

  <section class="section section--light">
    <div class="container faq-wrap">
      <div class="section-head center">
        <h2 class="section-title">Questions about the estimator</h2>
        <div class="brand-rule brand-rule--center"></div>
      </div>
      <div class="faq-list">
FAQ_HTML
      </div>
    </div>
  </section>

  <script>
  (function () {
    var $ = function (id) { return document.getElementById(id); };
    function money(l) {
      if (l >= 100) { var c = l / 100; return '₹' + (Math.round(c * 100) / 100) + ' crore'; }
      return '₹' + (Math.round(l * 100) / 100) + ' lakh';
    }
    function run() {
      var status = $('q_status').value, reported = $('q_reported').value, source = $('q_source').value;
      var assets = Math.max(0, parseFloat($('q_assets').value) || 0);
      var income = Math.max(0, parseFloat($('q_income').value) || 0);
      var html = '', summary = '';
      var base = assets + income;
      if (status === 'nr') {
        html = '<h3>Probably nothing to declare</h3><p>A person who was non-resident throughout does not report foreign assets in Schedule FA, so FAST-DS is not usually needed. If you were resident in any earlier year, answer for that year instead.</p>';
        summary = 'non-resident throughout';
      } else if (reported === 'yes') {
        html = '<h3>Probably nothing to declare</h3><p>If every asset and all income are already shown correctly in your returns, there is nothing to regularise. Do not file a declaration just to be safe: the amount paid is not refundable. A CA can check that your past Schedule FA and FSI entries are complete.</p>';
        summary = 'already reported';
      } else if (source === 'untaxed') {
        if (base > 100) {
          html = '<h3>The scheme may not be available</h3><p>Under Route 1 the asset value plus income must be <strong>₹1 crore or less</strong> in total. Yours is about ' + money(base) + '. The ceiling is a cut-off, not a slab, so you cannot declare part of it. Get advice on the alternatives before 31 Janember.</p>';
          summary = 'Route 1, above the ₹1 crore ceiling at ' + money(base);
        } else {
          var pay = base * 0.6;
          html = '<h3>Likely Route 1: pay about ' + money(pay) + '</h3><p>Tax of 30% plus an equal additional amount makes <strong>60%</strong> of the declared value of ' + money(base) + '. In return you get immunity from tax, penalty and prosecution under the Black Money Act for the declared asset or income.</p><p class="est-small">Asset value ' + money(assets) + ' plus income ' + money(income) + '. The final value depends on scheme valuation.</p>';
          summary = 'Route 1, declared value ' + money(base) + ', about ' + money(pay) + ' payable';
        }
      } else {
        var why = source === 'taxed' ? 'bought from income already taxed in India' : 'earned abroad while non-resident';
        if (assets > 500) {
          html = '<h3>The scheme may not be available</h3><p>Under Route 2 the total asset value must be <strong>₹5 crore or less</strong>. Yours is about ' + money(assets) + '. Get advice on the alternatives before 31 Janember.</p>';
          summary = 'Route 2, above the ₹5 crore ceiling at ' + money(assets);
        } else {
          html = '<h3>Likely Route 2: a fixed fee of ₹1 lakh</h3><p>Your asset was ' + why + ' but not shown in Schedule FA. Route 2 charges a fixed <strong>₹1 lakh</strong> for assets up to ₹5 crore and gives immunity from penalty and prosecution under the Black Money Act.</p>';
          if (assets <= 20) {
            html += '<p class="est-small">Worth asking a CA: the ₹10 lakh Schedule FA penalty does not apply where foreign assets other than immovable property total ₹20 lakh or less. Whether you still need the scheme depends on the type of asset and your past returns.</p>';
          }
          if (income > 0) {
            html += '<p class="est-small">You also entered income not offered to tax. That part may need Route 1 treatment, so have the mix reviewed by a CA.</p>';
          }
          summary = 'Route 2, assets ' + money(assets) + ', fee ₹1 lakh';
        }
      }
      $('estResult').innerHTML = html;
      var msg = 'Hello ASKN & Co. LLP, I used your FAST-DS estimator. Result: ' + summary + '. Please confirm and help me with the declaration.';
      $('estWa').href = 'https://wa.me/919849541701?text=' + encodeURIComponent(msg);
    }
    ['q_status', 'q_reported', 'q_source', 'q_assets', 'q_income'].forEach(function (id) {
      $(id).addEventListener('input', run); $(id).addEventListener('change', run);
    });
    $('estWa').addEventListener('click', function () { if (typeof gtag === 'function') gtag('event', 'fastds_estimator_wa'); });
    run();
  })();
  </script>
"""

def main():
    body = BODY.replace("WA_ICON", ba.ICON_WA).replace("PHONE_ICON", ba.ICON_PHONE).replace("FAQ_HTML", faq_html)
    page = ba.head(TITLE, DESC, URL, "website", schema) + body + ba.foot()
    out = ROOT / "fast-ds-estimator"
    out.mkdir(exist_ok=True)
    (out / "index.html").write_text(page, encoding="utf-8", newline="\n")
    print("built    fast-ds-estimator/")

if __name__ == "__main__":
    main()
