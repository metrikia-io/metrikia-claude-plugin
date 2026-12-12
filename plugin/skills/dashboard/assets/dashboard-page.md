# The page of the dashboard

The page, between the two fences below. Take everything between them, unchanged, and put the data in place of `__METRIKIA_DATA__` as the skill says.

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; form-action 'none'; base-uri 'none'">
<title>Metrikia</title>
<style>
*{box-sizing:border-box}
html{color-scheme:dark;background:#0d0f14;scroll-behavior:smooth}
body{margin:0;background:#0d0f14;color:#f4f4f5;font:400 15px/1.55 Geist,ui-sans-serif,system-ui,-apple-system,"Segoe UI",sans-serif;font-variant-numeric:tabular-nums;-webkit-font-smoothing:antialiased;overflow-x:clip}
::selection{background:color-mix(in srgb,#fd4b03 32%,transparent)}
h1,h2,h3,p,ul,ol,dl,dd,figure{margin:0;padding:0}
ul,ol{list-style:none}
button{font:inherit;color:inherit;background:none;border:0;padding:0;cursor:pointer}
:focus-visible{outline:2px solid #ff8a4c;outline-offset:3px}
.wrap{width:100%;max-width:1200px;margin:0 auto;padding:0 20px}
.hidden{display:none!important}

.brand{position:sticky;top:0;z-index:20;background:color-mix(in srgb,#0d0f14 82%,transparent);backdrop-filter:blur(14px);border-bottom:1px solid rgb(255 255 255/.08)}
.brand .wrap{display:flex;align-items:center;gap:22px;min-height:64px;flex-wrap:wrap;padding-top:8px;padding-bottom:8px}
.mark{display:inline-flex;align-items:center;gap:9px;font-weight:700;font-size:17px;letter-spacing:-.01em}
.tabs{display:flex;gap:6px;margin-left:auto}
.tabs button{padding:8px 16px;font-size:13.5px;font-weight:500;color:#a3a6ad;border:1px solid transparent;border-radius:999px;transition:color .2s cubic-bezier(.4,0,.2,1),border-color .2s cubic-bezier(.4,0,.2,1),background .2s cubic-bezier(.4,0,.2,1)}
.tabs button:hover{color:#f4f4f5}
.tabs button[aria-selected=true]{color:#f4f4f5;border-color:rgb(255 255 255/.16);background:rgb(255 255 255/.06)}

.hero{position:relative;overflow:clip;border-bottom:1px solid rgb(255 255 255/.08)}
.hero::before{content:"";position:absolute;inset:0;background:radial-gradient(ellipse 90% 320px at 50% 0,rgb(253 75 3/.14),transparent 70%);pointer-events:none}
.hero::after{content:"";position:absolute;inset:-40% -10% auto auto;width:720px;height:720px;background:radial-gradient(closest-side,rgb(253 75 3/.16),transparent);pointer-events:none}
.hero .wrap{position:relative;z-index:1;display:grid;grid-template-columns:minmax(0,1.5fr) minmax(280px,1fr);gap:clamp(28px,5vw,72px);align-items:center;padding-top:clamp(40px,7vh,84px);padding-bottom:clamp(36px,6vh,72px)}
.kicker{display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center;font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:#a3a6ad}
.kicker b{color:#ff8a4c;font-weight:600}
h1{margin-top:18px;font-size:clamp(28px,4.2vw,54px);line-height:1.06;letter-spacing:-.035em;font-weight:600;text-wrap:balance}
h1 em{font-style:normal;background:linear-gradient(90deg,#ffb48a,#fd4b03);-webkit-background-clip:text;background-clip:text;color:transparent}
h1 em.bad{background:none;color:#f87171}
.hero .lead{margin-top:18px;max-width:58ch;color:#a3a6ad;font-size:clamp(15px,1.3vw,17px)}
.big{border:1px solid rgb(255 255 255/.16);border-radius:20px;background:linear-gradient(180deg,color-mix(in srgb,#fd4b03 9%,#14161c),#14161c);box-shadow:inset 0 1px 0 rgb(255 255 255/.05),0 30px 80px -30px rgb(0 0 0/.6);padding:26px 26px 22px}
.lbl{font-size:12.5px;color:#a3a6ad}
.big .v{font-size:clamp(54px,7vw,84px);line-height:1;letter-spacing:-.04em;font-weight:600;margin:10px 0 12px}

.message{display:flex;gap:12px;align-items:flex-start;border:1px solid color-mix(in srgb,#f87171 45%,transparent);background:color-mix(in srgb,#f87171 9%,#0d0f14);border-radius:12px;padding:14px 16px;margin-top:22px}
.message.notice{border-color:rgb(255 255 255/.16);background:#14161c;color:#a3a6ad;font-size:13px}
.message svg{flex:none;margin-top:2px}

section{padding:clamp(44px,7vh,84px) 0;border-bottom:1px solid rgb(255 255 255/.08)}
.idx{display:flex;align-items:baseline;gap:12px;margin-bottom:24px;flex-wrap:wrap}
.idx .n{font-size:12px;letter-spacing:.08em;color:#ff8a4c;font-weight:600}
.idx h2{font-size:clamp(22px,2.6vw,32px);letter-spacing:-.03em;font-weight:600;line-height:1.15}
.idx p{color:#a3a6ad;font-size:14px;width:100%}

.grid{display:grid;gap:12px}
.grid>*{border:1px solid rgb(255 255 255/.08);border-radius:14px;background:#14161c;box-shadow:inset 0 1px 0 rgb(255 255 255/.05);padding:20px}
.kpis{grid-template-columns:repeat(auto-fit,minmax(178px,1fr));margin-top:24px}
.kpis .v{font-size:27px;font-weight:600;letter-spacing:-.02em;margin:6px 0 8px;line-height:1.1}
.change{display:inline-flex;align-items:center;gap:6px;font-size:13px;color:#a3a6ad}
.change svg{flex:none}
.change{flex-wrap:wrap;row-gap:0}
.change>span{white-space:nowrap}
.change small{color:#8a8e95;font-size:12px;white-space:nowrap}

.fig{cursor:help;border-radius:6px;transition:background .15s cubic-bezier(.4,0,.2,1)}
.fig:hover,.fig:focus-visible{background:color-mix(in srgb,#fd4b03 18%,transparent)}
#tip{position:fixed;z-index:60;max-width:320px;pointer-events:none;background:#1b1e25;border:1px solid rgb(255 255 255/.16);border-radius:12px;padding:10px 12px;font-size:12.5px;line-height:1.45;box-shadow:0 30px 80px rgb(0 0 0/.5);opacity:0;transform:translateY(4px);transition:opacity .12s,transform .12s}
#tip.on{opacity:1;transform:none}
#tip b{display:block;font-size:14px;font-weight:600}
#tip span{display:block;color:#a3a6ad}
#tip code{font:500 11.5px "Geist Mono",ui-monospace,SFMono-Regular,Menlo,monospace;color:#ff8a4c}

.plan{display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:24px;align-items:start}
.act{position:relative;display:grid;grid-template-columns:56px minmax(0,1fr);gap:0 14px;border:1px solid rgb(255 255 255/.08);border-radius:16px;background:#14161c;box-shadow:inset 0 1px 0 rgb(255 255 255/.05);padding:22px;transition:border-color .2s cubic-bezier(.4,0,.2,1),background .2s cubic-bezier(.4,0,.2,1)}
.act+.act{margin-top:14px}
.act.kept{border-color:color-mix(in srgb,#fd4b03 60%,transparent);background:color-mix(in srgb,#fd4b03 7%,#14161c)}
.act .rank{font-size:38px;line-height:1;font-weight:600;letter-spacing:-.04em;color:#8a8e95}
.act.kept .rank{color:#ff8a4c}
.chip{display:inline-flex;align-items:center;gap:6px;border:1px solid rgb(255 255 255/.16);border-radius:999px;padding:3px 10px;font-size:11.5px;font-weight:500;color:#a3a6ad;white-space:nowrap}
.chip.good{color:#5fc3cf;border-color:color-mix(in srgb,#5fc3cf 40%,transparent);background:color-mix(in srgb,#5fc3cf 10%,transparent)}
.chip.bad{color:#f87171;border-color:color-mix(in srgb,#f87171 45%,transparent);background:color-mix(in srgb,#f87171 10%,transparent)}
.warning.chip{color:color-mix(in srgb,#f59e0b 70%,#fff);border-color:color-mix(in srgb,#f59e0b 45%,transparent);background:color-mix(in srgb,#f59e0b 10%,transparent)}
.sign{width:8px;height:8px;border-radius:50%;background:#8a8e95;flex:none;display:inline-block}
.act h3{font-size:17px;line-height:1.3;font-weight:600;letter-spacing:-.01em;margin-top:10px;overflow-wrap:anywhere}
.act .move{font-size:clamp(19px,2vw,25px);letter-spacing:-.02em;font-weight:600;margin-top:4px;color:#f4f4f5}
.act .why{color:#a3a6ad;margin-top:8px;max-width:64ch}
.act dl{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:12px 22px;margin-top:16px;padding-top:14px;border-top:1px solid rgb(255 255 255/.08)}
.act dt{font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:#8a8e95}
.act dd{font-size:13.5px;margin-top:2px}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:44px;padding:10px 20px;border-radius:999px;border:1px solid rgb(255 255 255/.16);font-size:14px;font-weight:600;transition:background .2s cubic-bezier(.4,0,.2,1),border-color .2s cubic-bezier(.4,0,.2,1),color .2s cubic-bezier(.4,0,.2,1)}
.btn:hover{border-color:rgb(255 255 255/.4);background:rgb(255 255 255/.04)}
.btn.acc{background:#d83f02;border-color:#d83f02;color:#fff;box-shadow:0 10px 28px -10px rgb(253 75 3/.65)}
.btn.acc:hover{background:#c43902;border-color:#c43902}
.btn[disabled]{opacity:.4;cursor:not-allowed;box-shadow:none}
.act .btn{margin-top:18px}
.side{position:sticky;top:88px;border:1px solid rgb(255 255 255/.16);border-radius:20px;background:#14161c;box-shadow:inset 0 1px 0 rgb(255 255 255/.05),0 30px 80px -30px rgb(0 0 0/.6);padding:22px}
.side .v{font-size:34px;letter-spacing:-.03em;font-weight:600;line-height:1.1;margin:6px 0 4px}
.side .btn{width:100%;margin-top:18px}
.side p{font-size:13px;color:#a3a6ad}
.side p+p{margin-top:8px}

.legend{display:flex;gap:18px;font-size:12.5px;color:#a3a6ad;margin-bottom:12px;flex-wrap:wrap}
.legend span{display:inline-flex;align-items:center;gap:7px}
.key{width:14px;height:8px;border-radius:999px;display:inline-block}
.scroll{overflow-x:auto}
table{width:100%;border-collapse:collapse;font-size:13.5px}
th{font-weight:500;text-align:right;color:#8a8e95;font-size:11.5px;letter-spacing:.04em;padding:8px 10px;border-bottom:1px solid rgb(255 255 255/.16);white-space:nowrap}
td{padding:14px 10px;border-bottom:1px solid rgb(255 255 255/.08);text-align:right;vertical-align:middle;white-space:nowrap}
th:first-child,td:first-child{text-align:left;padding-left:0;white-space:normal;min-width:210px}
td.bars{width:30%;min-width:200px;text-align:left}
.label{display:flex;gap:9px;align-items:baseline;overflow-wrap:anywhere;line-height:1.35}
.label .sign{transform:translateY(-1px)}
.sub{display:block;font-size:12px;color:#8a8e95;margin-top:2px}
.share{display:block;height:8px;border-radius:999px;min-width:2px;background:#8a8e95;opacity:.6}
.share.s{background:linear-gradient(90deg,#2e9aa6,#5fc3cf);opacity:1;margin-top:3px}
tr:hover .share{filter:brightness(1.15)}
td .change{display:flex;justify-content:flex-end;margin-top:2px;font-size:12px}
tfoot td{border-top:1px solid rgb(255 255 255/.16);border-bottom:0;color:#a3a6ad}

.two{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr));gap:24px}
.card{border:1px solid rgb(255 255 255/.08);border-radius:20px;background:#14161c;box-shadow:inset 0 1px 0 rgb(255 255 255/.05);padding:22px;min-width:0}
.card h3{font-size:15px;font-weight:600;letter-spacing:-.01em}
.card .hint{color:#8a8e95;font-size:12.5px;margin:2px 0 14px}
svg text{font:400 11px Geist,ui-sans-serif,system-ui,sans-serif;fill:#8a8e95}
svg text.lab{fill:#f4f4f5;font-size:12px}
.comparison{padding:14px 0;border-top:1px solid rgb(255 255 255/.08)}
.comparison:first-of-type{border-top:0}
.comparison .row{display:flex;justify-content:space-between;gap:12px;font-size:13.5px;margin-bottom:6px;flex-wrap:wrap}
.comparison .row span:last-child{color:#a3a6ad}

.rel{grid-template-columns:repeat(auto-fit,minmax(260px,1fr))}
.rel .t{display:flex;gap:8px;align-items:center;font-size:11.5px;letter-spacing:.08em;text-transform:uppercase;color:#a3a6ad;margin-bottom:8px}

.crea{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,270px),1fr));gap:16px}
.adcard{border:1px solid rgb(255 255 255/.08);border-radius:16px;background:#14161c;box-shadow:inset 0 1px 0 rgb(255 255 255/.05);overflow:hidden;display:flex;flex-direction:column;transition:border-color .2s cubic-bezier(.4,0,.2,1),transform .2s cubic-bezier(.4,0,.2,1)}
.adcard:hover{border-color:rgb(255 255 255/.16);transform:translateY(-2px)}
.adcard .visual{height:112px;border-bottom:1px solid rgb(255 255 255/.08);background:linear-gradient(135deg,color-mix(in srgb,#8a8e95 26%,#14161c),#14161c 70%);display:flex;align-items:flex-end;justify-content:space-between;padding:14px}
.adcard .visual.tone-good{background:linear-gradient(135deg,color-mix(in srgb,#5fc3cf 26%,#14161c),#14161c 70%)}
.adcard .visual.tone-bad{background:linear-gradient(135deg,color-mix(in srgb,#f87171 26%,#14161c),#14161c 70%)}
.adcard .visual.tone-watch{background:linear-gradient(135deg,color-mix(in srgb,#f59e0b 26%,#14161c),#14161c 70%)}
.adcard .visual strong{font-size:34px;line-height:1;letter-spacing:-.04em;font-weight:600}
.adcard .visual .chip{background:#0d0f14}
.adcard .inner{padding:16px;display:flex;flex-direction:column;gap:12px;flex:1}
.adcard h3{font-size:14px;line-height:1.35;font-weight:600;overflow-wrap:anywhere}
.adcard dl{display:grid;grid-template-columns:1fr 1fr;gap:10px 14px}
.adcard dt{font-size:11.5px;color:#8a8e95}
.adcard dd{font-size:15px;font-weight:600;letter-spacing:-.01em}
.adcard .q{font-size:13px;color:#a3a6ad;margin-top:auto}
.adcard .q small{display:block;color:#8a8e95;margin-top:4px}

.brief{border:1px solid rgb(255 255 255/.08);border-radius:20px;background:#14161c;box-shadow:inset 0 1px 0 rgb(255 255 255/.05);overflow:hidden;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.2fr)}
.brief+.brief{margin-top:16px}
.brief .l{padding:26px;border-right:1px solid rgb(255 255 255/.08);background:linear-gradient(160deg,color-mix(in srgb,#fd4b03 10%,#14161c),#14161c 60%)}
.brief .r{padding:26px;min-width:0}
.brief .hook{font-size:clamp(22px,2.6vw,32px);line-height:1.14;letter-spacing:-.03em;font-weight:600;margin-top:14px;text-wrap:balance}
.brief h3{font-size:13px;color:#a3a6ad;font-weight:500;margin-top:10px}
.steps{display:grid;grid-template-columns:repeat(auto-fit,minmax(120px,1fr));gap:8px}
.steps li{border:1px solid rgb(255 255 255/.08);border-radius:12px;padding:10px 12px;font-size:12.5px;line-height:1.4;background:rgb(255 255 255/.04);min-height:84px}
.steps li b{display:block;color:#ff8a4c;font-size:11px;letter-spacing:.08em;font-weight:600;margin-bottom:4px}
.copy{margin-top:14px;border-left:2px solid #fd4b03;padding:2px 0 2px 14px;white-space:pre-wrap}
.brief dl{margin-top:16px;display:grid;gap:8px;font-size:13px}
.brief dt{color:#8a8e95;font-size:11.5px;letter-spacing:.08em;text-transform:uppercase}
.brief dd{color:#a3a6ad}

footer{padding:34px 0 60px;color:#8a8e95;font-size:12.5px}
footer .wrap{display:flex;gap:10px 26px;flex-wrap:wrap;align-items:center}
footer .ok{color:#a3a6ad}
.clipboard{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}

.rise{opacity:0;transform:translateY(14px);animation:rise .6s cubic-bezier(.4,0,.2,1) forwards}
@keyframes rise{to{opacity:1;transform:none}}
@media (prefers-reduced-motion:reduce){.rise{animation:none;opacity:1;transform:none}html{scroll-behavior:auto}*{transition:none!important}}
@media (max-width:900px){.hero .wrap,.plan,.brief{grid-template-columns:minmax(0,1fr)}.brief .l{border-right:0;border-bottom:1px solid rgb(255 255 255/.08)}.side{position:static}}
@media (max-width:560px){.tabs{margin-left:0;width:100%}.tabs button{flex:1;padding:8px 6px}.act{grid-template-columns:minmax(0,1fr)}.act .rank{font-size:24px;margin-bottom:8px}.act .btn{width:100%}}
@media print{.brand,.btn,.tabs{display:none}.view{display:block!important}h1 em{background:none;color:#fd4b03}}
</style>
</head>
<body>
<div id="app"></div>
<div id="tip" role="status"></div>
<script type="application/json" id="data">__METRIKIA_DATA__</script>
<script>
(function () {
  'use strict';
  var data = JSON.parse(document.getElementById('data').textContent);
  var FR = data.lang === 'fr';
  var LOCALE = FR ? 'fr-FR' : 'en-GB';
  var NO_BREAK_SPACE = String.fromCharCode(160);
  var WORDS = FR ? {
    growth: 'Croissance', creative: 'Créas', proof: 'Preuves', versus: 'contre', readOn: 'Lu le', before: 'avant',
    act: 'À décider', actLead: 'Chaque ligne se garde ou se refuse. Rien n\'est appliqué depuis cette page.',
    keep: 'Je garde', kept: 'Gardée', plan: 'Votre plan', perDay: 'par jour', upTo: 'jusqu\'à', none: 'Aucune ligne gardée',
    copy: 'Copier mes décisions', copied: 'Copié', copyText: 'Copier le texte', more: 'dépense en plus, au plus', less: 'dépense en moins',
    same: 'La dépense ne change pas', unknown: 'Montant à confirmer avant d\'appliquer', spendNow: 'Dépense actuelle',
    effect: 'Effet attendu', stop: 'On arrête si', adviceOf: 'Conseil de', keepMsg: 'Je garde ces lignes :', dropMsg: 'Je refuse :',
    moneyTitle: 'Où va l\'argent', moneyLead: 'La dépense, et les ventes que Metrikia crédite à chaque campagne.',
    campaign: 'Campagne', ad: 'Pub', spend: 'Dépense', credited: 'Ventes créditées', sales: 'Ventes', roas: 'ROAS crédité', cps: 'Coût par vente', platRoas: 'ROAS régie',
    trend: 'Ce qui a bougé', gapTitle: 'Ce que les régies déclarent', gapLead: 'Leur propre façon de compter, à côté de ce que Metrikia crédite. Un écart est un repère, pas la preuve d\'une panne.',
    claimed: 'déclaré par la régie', creditedBy: 'crédité par Metrikia',
    rel: 'Peut-on s\'y fier', ok: 'Fiable', watch: 'À surveiller', broken: 'Pas fiable',
    mapTitle: 'Dépense et rendement des pubs', mapLead: 'À droite, l\'argent. En haut, ce qu\'il rapporte.', account: 'compte', adsTitle: 'Les pubs qui comptent',
    freq: 'Répétition 7 j', ctr: 'Taux de clic', nextTitle: 'Les prochaines pubs à faire', isNew: 'Nouveau', taken: 'Repris de ce qui vend', judged: 'On la juge sur',
    proofLead: 'Chaque chiffre de cette page, l\'endroit où il a été lu, et sa période.', figure: 'Chiffre', shown: 'Affiché', tool: 'Lecture', reads: 'Ce qui a été demandé', where: 'Champ',
    checks: 'chiffres sourcés', cross: 'recoupements justes', unchecked: 'Recoupements non exécutés sur cette page.',
    mismatch: 'Le total annoncé ne correspond pas aux lignes.', says: 'annonce', linesSay: 'les lignes font bouger la dépense de', upTo: 'à', ask: 'Demandez avant d\'appliquer.',
    kinds: {raise: 'Augmenter', lower: 'Baisser', pause: 'Couper', start: 'Lancer', make: 'Créer', fix: 'Corriger'},
    clients: 'Les clients', clientsLead: 'Chaque client sur la même période, dans sa devise. Un total ne réunit que les clients d\'une même devise.',
    client: 'Client', mer: 'MER', leads: 'Leads', cpl: 'Coût par lead', lastSync: 'Dernière synchro', never: 'Jamais lue',
    totalWord: 'Total', ofClients: 'clients', computed: 'Calculé à partir des lignes des clients'
  } : {
    growth: 'Growth', creative: 'Creative', proof: 'Proof', versus: 'against', readOn: 'Read on', before: 'before',
    act: 'To decide', actLead: 'Keep or refuse each line. Nothing is applied from this page.',
    keep: 'Keep', kept: 'Kept', plan: 'Your plan', perDay: 'a day', upTo: 'up to', none: 'No line kept',
    copy: 'Copy my decisions', copied: 'Copied', copyText: 'Copy the text', more: 'more spend, at most', less: 'less spend',
    same: 'The spend does not change', unknown: 'Amount to confirm before applying', spendNow: 'Spend today',
    effect: 'Expected effect', stop: 'We stop if', adviceOf: 'Advice of', keepMsg: 'I keep these lines:', dropMsg: 'I refuse:',
    moneyTitle: 'Where the money goes', moneyLead: 'The spend, and the sales Metrikia credits to each campaign.',
    campaign: 'Campaign', ad: 'Ad', spend: 'Spend', credited: 'Credited sales', sales: 'Sales', roas: 'Credited ROAS', cps: 'Cost per sale', platRoas: 'Platform ROAS',
    trend: 'What moved', gapTitle: 'What the platforms report', gapLead: 'Their own way of counting, beside what Metrikia credits. A gap is context, not the proof of a fault.',
    claimed: 'reported by the platform', creditedBy: 'credited by Metrikia',
    rel: 'Can you rely on it', ok: 'Reliable', watch: 'Watch', broken: 'Not reliable',
    mapTitle: 'Spend and return of the ads', mapLead: 'To the right, the money. Upwards, what it returns.', account: 'account', adsTitle: 'The ads that count',
    freq: 'Frequency 7 d', ctr: 'Click rate', nextTitle: 'The next ads to make', isNew: 'New', taken: 'Taken from what sells', judged: 'Judged on',
    proofLead: 'Every figure of this page, where it was read, and its period.', figure: 'Figure', shown: 'Shown', tool: 'Reading', reads: 'What was asked', where: 'Field',
    checks: 'figures with a source', cross: 'cross-checks right', unchecked: 'The cross-checks did not run on this page.',
    mismatch: 'The announced total does not match the lines.', says: 'announces', linesSay: 'the lines move the spend from', upTo: 'to', ask: 'Ask before applying.',
    kinds: {raise: 'Raise', lower: 'Lower', pause: 'Pause', start: 'Start', make: 'Make', fix: 'Fix'},
    clients: 'The clients', clientsLead: 'Each client over the same period, in its own currency. A total holds the clients of one currency only.',
    client: 'Client', mer: 'MER', leads: 'Leads', cpl: 'Cost per lead', lastSync: 'Last sync', never: 'Never read',
    totalWord: 'Total', ofClients: 'clients', computed: 'Worked out from the rows of the clients'
  };
  var proofs = [];
  var kept = {};
  var sources = data.sources || {};

  function el(tag, className, text) {
    var node = document.createElement(tag);
    if (className) node.className = className;
    if (text !== undefined && text !== null) node.textContent = String(text);
    return node;
  }
  function prop(thing, key) { return thing[key]; }
  function add(parent) {
    for (var i = 1; i < arguments.length; i += 1) if (arguments[i]) parent.appendChild(arguments[i]);
    return parent;
  }
  var SVG_NAMESPACE = (function () {
    var holder = document.createElement('div');
    holder.innerHTML = '<svg></svg>';
    return holder.firstChild.namespaceURI;
  })();
  function svg(tag, attributes) {
    var node = document.createElementNS(SVG_NAMESPACE, tag);
    Object.keys(attributes || {}).forEach(function (name) { node.setAttribute(name, attributes[name]); });
    return node;
  }
  function isNumber(value) { return typeof value === 'number' && isFinite(value); }

  function money(value, digits, currency) {
    var places = digits === undefined ? (Math.abs(value) < 1000 && value % 1 !== 0 ? 2 : 0) : digits;
    return new Intl.NumberFormat(LOCALE, {style: 'currency', currency: currency || data.currency, minimumFractionDigits: places, maximumFractionDigits: places}).format(value);
  }
  function number(value, digits) { return new Intl.NumberFormat(LOCALE, {maximumFractionDigits: digits === undefined ? 2 : digits}).format(value); }
  function show(value, format, currency) {
    if (!isNumber(value)) return '-';
    if (format === 'money') return money(value, undefined, currency);
    if (format === 'percent') return number(value, 1) + (FR ? NO_BREAK_SPACE + '%' : '%');
    if (format === 'ratio') return new Intl.NumberFormat(LOCALE, {minimumFractionDigits: 2, maximumFractionDigits: 2}).format(value);
    return number(value);
  }
  function day(text) {
    var date = new Date(text + 'T12:00:00Z');
    return isNaN(date) ? text : new Intl.DateTimeFormat(LOCALE, {day: 'numeric', month: 'short', timeZone: 'UTC'}).format(date);
  }
  function span(period) {
    var sameMonth = period.start.slice(0, 7) === period.end.slice(0, 7);
    return (sameMonth ? String(Number(period.start.slice(8))) : day(period.start)) + (FR ? ' au ' : ' to ') + day(period.end);
  }
  function signed(value) { return (value > 0 ? '+' : '') + money(value); }

  function figure(text, label, source, field) {
    var origin = sources[source] || {};
    var node = el('span', 'fig', text);
    node.tabIndex = 0;
    var lines = [label, origin.tool, origin.reads, field];
    node.addEventListener('mouseenter', function () { tip(node, text, lines); });
    node.addEventListener('focus', function () { tip(node, text, lines); });
    node.addEventListener('mouseleave', untip);
    node.addEventListener('blur', untip);
    proofs.push({label: label, text: text, tool: origin.tool || '', reads: origin.reads || '', field: field || ''});
    return node;
  }
  var bubble = document.getElementById('tip');
  function tip(target, value, lines) {
    bubble.textContent = '';
    add(bubble, el('b', '', value));
    lines.forEach(function (line, index) { if (line) add(bubble, el(index === lines.length - 1 ? 'code' : 'span', '', line)); });
    var box = target.getBoundingClientRect();
    var size = bubble.getBoundingClientRect();
    var left = Math.min(Math.max(8, box.left + box.width / 2 - size.width / 2), window.innerWidth - size.width - 8);
    var top = box.y - size.height - 10;
    var place = prop(bubble, 'style');
    place['left'] = left + 'px';
    place['top'] = (top < 8 ? box.bottom + 10 : top) + 'px';
    bubble.className = 'on';
  }
  function untip() { bubble.className = ''; }

  function icon(kind) {
    var color = {good: '#5fc3cf', ok: '#5fc3cf', bad: '#f87171', broken: '#f87171', watch: '#f59e0b'}[kind] || '#8a8e95';
    var path = {good: 'M3 8.5l3.2 3L13 4.5', ok: 'M3 8.5l3.2 3L13 4.5', bad: 'M4 4l8 8M12 4l-8 8', broken: 'M4 4l8 8M12 4l-8 8', watch: 'M8 3.2v6M8 12.4v.2', up: 'M8 13V3M3.8 7L8 3l4.2 4', down: 'M8 3v10M3.8 9L8 13l4.2-4', flat: 'M3 8h10'}[kind];
    var node = svg('svg', {width: 13, height: 13, viewBox: '0 0 16 16', fill: 'none', 'aria-hidden': 'true'});
    return add(node, svg('path', {d: path, stroke: color, 'stroke-width': 2, 'stroke-linecap': 'round', 'stroke-linejoin': 'round'}));
  }
  function cube() {
    var node = svg('svg', {width: 24, height: 24, viewBox: '0 0 100 100', 'aria-hidden': 'true'});
    return add(node, svg('polygon', {points: '50,6 92,29 50,52 8,29', fill: '#ff8a4c'}), svg('polygon', {points: '8,29 50,52 50,96 8,73', fill: '#fd4b03'}), svg('polygon', {points: '92,29 50,52 50,96 92,73', fill: '#b13602'}), svg('ellipse', {cx: 22, cy: 55, rx: 4.2, ry: 6.2, fill: '#fff'}), svg('ellipse', {cx: 36, cy: 63, rx: 4.2, ry: 6.2, fill: '#fff'}));
  }
  function chip(text, tone) {
    var node = el('span', 'chip ' + (tone === 'watch' ? 'warning' : tone || 'neutral'));
    if (tone && tone !== 'neutral') add(node, icon(tone));
    return add(node, document.createTextNode(text));
  }
  function platformDot(platform) {
    var node = el('span', 'sign');
    var color = {meta: '#4c8bf5', google_ads: '#f5b544', google: '#f5b544', tiktok: '#ff5a6e'}[platform];
    if (color) prop(node, 'style').background = color;
    return node;
  }
  function delta(value, previous, better, format, given, currency) {
    var known = isNumber(value) && isNumber(previous) && previous !== 0;
    if (!known && !isNumber(given)) return null;
    var change = known ? (value - previous) / Math.abs(previous) * 100 : given;
    var direction = Math.abs(change) < 0.05 ? 'flat' : change > 0 ? 'up' : 'down';
    var node = el('span', 'change');
    var arrow = icon(direction);
    var good = better === 'none' || !better || direction === 'flat' ? null : better === direction;
    arrow.firstChild.setAttribute('stroke', good === null ? '#a3a6ad' : good ? '#5fc3cf' : '#f87171');
    add(node, arrow, el('span', '', (change > 0 ? '+' : '') + number(change, 1) + (FR ? NO_BREAK_SPACE + '%' : '%')));
    return known ? add(node, el('small', '', WORDS.before + ' ' + show(previous, format, currency))) : node;
  }

  function section(order, title, lead) {
    var node = el('section');
    var wrap = add(node, el('div', 'wrap')).firstChild;
    var head = add(el('div', 'idx'), el('span', 'n', String(order).padStart(2, '0')), el('h2', '', title));
    if (lead) add(head, el('p', '', lead));
    add(wrap, head);
    node.body = wrap;
    return node;
  }

  function hero() {
    var headline = data.headline || {};
    var node = el('header', 'hero');
    var wrap = el('div', 'wrap');
    var left = el('div', 'rise');
    var kicker = add(el('div', 'kicker'), el('b', '', data.account), el('span', '', span(data.period)));
    if (data.comparedWith) add(kicker, el('span', '', WORDS.versus + ' ' + span(data.comparedWith)));
    add(left, kicker, title(headline));
    if (headline.lead) add(left, el('p', 'lead', headline.lead));
    if (data.notice) add(left, add(el('div', 'message notice'), el('span', '', data.notice)));
    add(wrap, left);
    var lead = (data.kpis || []).filter(function (kpi) { return kpi.hero; })[0];
    if (lead) add(wrap, bigFigure(lead));
    return add(node, wrap);
  }
  function title(headline) {
    var node = el('h1');
    var sentence = headline.sentence || '';
    var at = headline.accent ? sentence.indexOf(headline.accent) : -1;
    if (at < 0) return add(node, document.createTextNode(sentence));
    return add(node, document.createTextNode(sentence.slice(0, at)), el('em', headline.tone === 'bad' ? 'bad' : '', headline.accent), document.createTextNode(sentence.slice(at + headline.accent.length)));
  }
  function bigFigure(kpi) {
    var node = el('div', 'big rise');
    prop(node, 'style').animationDelay = '.12s';
    var value = add(el('div', 'v'), figure(show(kpi.value, kpi.format), kpi.label, kpi.source, kpi.field));
    return add(node, el('div', 'lbl', kpi.label), value, delta(kpi.value, kpi.previous, kpi.better, kpi.format));
  }

  function kpis() {
    var list = (data.kpis || []).filter(function (kpi) { return !kpi.hero; });
    if (!list.length) return null;
    var grid = el('div', 'grid kpis');
    list.forEach(function (kpi) {
      add(grid, add(el('div'), el('div', 'lbl', kpi.label), add(el('div', 'v'), figure(show(kpi.value, kpi.format), kpi.label, kpi.source, kpi.field)), delta(kpi.value, kpi.previous, kpi.better, kpi.format)));
    });
    return add(el('div', 'wrap'), grid);
  }

  function mismatch() {
    var gap = data.planMismatch;
    if (!gap) return null;
    var text = WORDS.mismatch + ' ' + (prop(gap, 'by') ? prop(gap, 'by') + ' ' : '') + WORDS.says + ' ' + signed(gap.announced) + ' ' + WORDS.perDay + ', ' + WORDS.linesSay + ' ' + signed(gap.min) + ' ' + WORDS.upTo + ' ' + signed(gap.max) + ' ' + WORDS.perDay + '. ' + WORDS.ask;
    var node = el('div', 'message');
    prop(node, 'style').margin = '0 0 18px';
    return add(node, icon('broken'), el('span', '', text));
  }
  function moneyOf(action) {
    var change = action.dailyChange;
    if (!change) return WORDS.unknown;
    if (change.min === 0 && change.max === 0) return WORDS.same;
    if (change.min === change.max) return signed(change.max) + ' ' + WORDS.perDay;
    return WORDS.upTo + ' ' + signed(change.max) + ' ' + WORDS.perDay;
  }
  function actions(order) {
    var list = data.actions || [];
    if (!list.length) return null;
    var node = section(order, WORDS.act, WORDS.actLead);
    add(node.body, mismatch());
    var plan = el('div', 'plan');
    var column = el('div');
    var side = el('aside', 'side');
    list.forEach(function (action, index) { add(column, actionCard(action, index, function () { refreshPlan(side, list); })); });
    refreshPlan(side, list);
    add(node.body, add(plan, column, side));
    return node;
  }
  function actionCard(action, index, changed) {
    var card = el('article', 'act');
    var body = el('div');
    var tone = {raise: 'good', start: 'watch', lower: 'watch', pause: 'bad'}[action.kind];
    add(body, chip(WORDS.kinds[action.kind], tone), el('h3', '', action.object), el('div', 'move', action.what), el('p', 'why', action.why));
    var facts = el('dl');
    add(facts, fact(WORDS.spend, figure(moneyOf(action), action.object, action.source, action.field)));
    if (action.estimate) add(facts, fact(WORDS.effect, document.createTextNode(action.estimate)));
    if (action.stopWhen) add(facts, fact(WORDS.stop, document.createTextNode(action.stopWhen)));
    add(facts, fact(WORDS.adviceOf, document.createTextNode(prop(action, 'by'))));
    var button = el('button', 'btn', WORDS.keep);
    button.type = 'button';
    button.setAttribute('aria-pressed', 'false');
    button.addEventListener('click', function () {
      kept[index] = !kept[index];
      card.classList.toggle('kept', kept[index]);
      button.textContent = kept[index] ? WORDS.kept : WORDS.keep;
      button.classList.toggle('acc', kept[index]);
      button.setAttribute('aria-pressed', String(kept[index]));
      changed();
    });
    add(body, facts, button);
    return add(card, el('div', 'rank', index + 1), body);
  }
  function fact(name, value) { return add(el('div'), el('dt', '', name), add(el('dd'), value)); }
  function refreshPlan(side, list) {
    var chosen = list.filter(function (_, index) { return kept[index]; });
    var known = chosen.filter(function (action) { return action.dailyChange; });
    var low = known.reduce(function (sum, action) { return sum + action.dailyChange.min; }, 0);
    var high = known.reduce(function (sum, action) { return sum + action.dailyChange.max; }, 0);
    side.textContent = '';
    add(side, el('div', 'lbl', WORDS.plan), el('div', 'v', chosen.length ? (low === high ? signed(high) : WORDS.upTo + ' ' + signed(high)) : '0 / ' + list.length));
    add(side, el('p', '', chosen.length ? WORDS.perDay + ', ' + (high > 0 ? WORDS.more : high < 0 ? WORDS.less : WORDS.same) : WORDS.none));
    if (isNumber(data.spendPerDay)) add(side, el('p', '', WORDS.spendNow + ' : ' + money(data.spendPerDay) + ' ' + WORDS.perDay));
    if (known.length < chosen.length) add(side, add(el('p'), chip(WORDS.unknown, 'bad')));
    var button = el('button', 'btn acc', WORDS.copy);
    button.type = 'button';
    button.disabled = !chosen.length;
    button.addEventListener('click', function () { copy(decisions(list), button, WORDS.copy); });
    add(side, button);
  }
  function decisions(list) {
    function line(action) { return (list.indexOf(action) + 1) + '. ' + action.object + ' : ' + action.what + ' (' + moneyOf(action) + ')'; }
    var yes = [];
    var no = [];
    list.forEach(function (action, index) { (kept[index] ? yes : no).push(line(action)); });
    return [WORDS.keepMsg].concat(yes, no.length ? [WORDS.dropMsg].concat(no) : []).join('\n');
  }
  function copy(text, button, label) {
    function done() { button.textContent = WORDS.copied; setTimeout(function () { button.textContent = label; }, 1600); }
    function byHand() {
      var area = el('textarea', 'clipboard');
      area.value = text;
      document.body.appendChild(area);
      area.focus();
      area.setSelectionRange(0, text.length);
      var worked = document.execCommand('copy');
      area.remove();
      if (worked) done();
    }
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(done, byHand);
    else byHand();
  }

  function legend(pairs) {
    var node = el('div', 'legend');
    pairs.forEach(function (pair) {
      var key = el('span', 'key');
      prop(key, 'style').background = pair[1];
      add(node, add(el('span'), key, document.createTextNode(pair[0])));
    });
    return node;
  }
  function campaigns(order) {
    var list = (data.campaigns || []).slice().sort(function (a, b) { return (b.spend || 0) - (a.spend || 0); });
    if (!list.length) return null;
    var node = section(order, WORDS.moneyTitle, WORDS.moneyLead);
    var top = Math.max.apply(null, Array.from(list, function (row) { return Math.max(row.spend || 0, row.revenue || 0); })) || 1;
    var table = el('table');
    var head = el('tr');
    [WORDS.campaign, '', WORDS.spend, WORDS.credited, WORDS.roas, WORDS.cps, WORDS.platRoas].forEach(function (name) { var cell = el('th', '', name); cell.scope = 'col'; add(head, cell); });
    add(table, add(el('thead'), head));
    var body = el('tbody');
    list.forEach(function (row) { add(body, campaignRow(row, top)); });
    add(node.body, legend([[WORDS.spend, '#8a8e95'], [WORDS.credited, '#5fc3cf']]), add(el('div', 'scroll'), add(table, body)));
    return node;
  }
  function campaignRow(row, top) {
    var line = el('tr');
    var name = add(el('td'), add(el('span', 'label'), platformDot(row.platform), add(el('span'), document.createTextNode(prop(row, 'name')), el('span', 'sub', [row.platformName || row.platform, row.note].filter(Boolean).join(', ')))));
    if (row.verdict) add(name.firstChild.lastChild, add(el('span', 'sub'), chip(row.verdict, row.tone)));
    var bars = el('td', 'bars');
    [['share', row.spend], ['share s', row.revenue]].forEach(function (pair) {
      var bar = el('i', pair[0]);
      prop(bar, 'style').width = Math.max(0, pair[1] || 0) / top * 100 + '%';
      add(bars, bar);
    });
    add(line, name, bars);
    [['spend', 'money'], ['revenue', 'money'], ['roas', 'ratio'], ['costPerSale', 'money'], ['platformRoas', 'ratio']].forEach(function (pair) {
      var cell = el('td');
      add(cell, isNumber(row[pair[0]]) ? figure(show(row[pair[0]], pair[1]), prop(row, 'name'), row.source, pair[0]) : document.createTextNode('-'));
      add(line, cell);
    });
    return line;
  }

  var CLIENT_COLUMNS = [['spend', 'spend'], ['sales', 'sales'], ['mer', 'mer'], ['costPerSale', 'cps'], ['leads', 'leads'], ['costPerLead', 'cpl']];
  function kpiOf(holder, key) { return (holder.kpis || []).filter(function (kpi) { return kpi.key === key; })[0]; }
  function clients(order) {
    var list = data.clients || [];
    if (!list.length) return null;
    var node = section(order, WORDS.clients, WORDS.clientsLead);
    var columns = CLIENT_COLUMNS.filter(function (column) { return list.some(function (client) { return kpiOf(client, column[0]); }); });
    var table = el('table');
    var head = el('tr');
    [WORDS.client].concat(Array.from(columns, function (column) { return WORDS[column[1]]; }), [WORDS.lastSync]).forEach(function (name) { var cell = el('th', '', name); cell.scope = 'col'; add(head, cell); });
    add(table, add(el('thead'), head));
    var body = el('tbody');
    list.forEach(function (client) { add(body, clientRow(client, columns)); });
    add(table, body);
    var totals = data.clientTotals || [];
    if (totals.length) {
      var foot = el('tfoot');
      totals.forEach(function (total) { add(foot, totalRow(total, columns)); });
      add(table, foot);
    }
    add(node.body, add(el('div', 'scroll'), table));
    return node;
  }
  function clientRow(client, columns) {
    var line = el('tr');
    var tone = {ok: 'good', watch: 'watch', broken: 'bad'}[client.level];
    var label = add(el('span'), document.createTextNode(prop(client, 'name')), el('span', 'sub', client.currency));
    if (tone) {
      add(label, add(el('span', 'sub'), chip(WORDS[client.level], tone)));
      if (client.reason) add(label, el('span', 'sub', client.reason));
      var origin = sources[client.source] || {};
      proofs.push({label: prop(client, 'name') + ', ' + WORDS[client.level], text: client.reason || '', tool: origin.tool || '', reads: origin.reads || '', field: ''});
    }
    add(line, add(el('td'), add(el('span', 'label'), label)));
    columns.forEach(function (column) {
      var kpi = kpiOf(client, column[0]);
      var cell = el('td');
      if (!kpi || !isNumber(kpi.value)) {
        add(line, add(cell, document.createTextNode('-')));
        return;
      }
      add(cell, figure(show(kpi.value, kpi.format, client.currency), prop(client, 'name') + ', ' + (kpi.label || WORDS[column[1]]), kpi.source, kpi.field));
      add(cell, delta(kpi.value, kpi.previous, kpi.better, kpi.format, kpi.change, client.currency));
      add(line, cell);
    });
    var synced = client.syncedAt === null ? WORDS.never : client.syncedAt ? day(String(client.syncedAt).slice(0, 10)) : '-';
    add(line, el('td', '', synced));
    return line;
  }
  function computed(text, label, how) {
    var node = el('span', 'fig', text);
    node.tabIndex = 0;
    var lines = [label, WORDS.computed, how];
    node.addEventListener('mouseenter', function () { tip(node, text, lines); });
    node.addEventListener('focus', function () { tip(node, text, lines); });
    node.addEventListener('mouseleave', untip);
    node.addEventListener('blur', untip);
    proofs.push({label: label, text: text, tool: WORDS.computed, reads: how, field: ''});
    return node;
  }
  function totalRow(total, columns) {
    var line = el('tr');
    var name = WORDS.totalWord + ' ' + total.currency;
    add(line, add(el('td'), add(el('span', 'label'), add(el('span'), document.createTextNode(name), el('span', 'sub', total.clients + ' ' + WORDS.ofClients)))));
    var formats = {spend: 'money', sales: 'money', mer: 'ratio', costPerSale: 'money'};
    var better = {spend: 'none', sales: 'up', mer: 'up', costPerSale: 'down'};
    var now = total.value || {};
    columns.forEach(function (column) {
      var key = column[0];
      var cell = el('td');
      if (!formats[key] || !isNumber(now[key])) {
        add(line, add(cell, document.createTextNode('-')));
        return;
      }
      add(cell, computed(show(now[key], formats[key], total.currency), name + ', ' + WORDS[column[1]], total.clients + ' ' + WORDS.ofClients));
      add(cell, delta(now[key], (total.previous || {})[key], better[key], formats[key], undefined, total.currency));
      add(line, cell);
    });
    add(line, el('td', '', ''));
    return line;
  }

  function lineChart(series) {
    var card = add(el('figure', 'card'), el('h3', '', series.label), el('p', 'hint', series.hint || ''));
    var points = series.points;
    var width = 520, height = 190, left = 8, right = 64, topEdge = 18, bottom = 26;
    var values = Array.from(points, function (point) { return point.value; });
    var high = Math.max.apply(null, values), low = Math.min(0, Math.min.apply(null, values));
    function x(index) { return left + index * (width - left - right) / (points.length - 1); }
    function y(value) { return topEdge + (high - value) / ((high - low) || 1) * (height - topEdge - bottom); }
    var chart = svg('svg', {viewBox: '0 0 ' + width + ' ' + height, width: '100%', role: 'img', 'aria-label': series.label});
    [0, 0.5, 1].forEach(function (part) { add(chart, svg('line', {x1: left, x2: width - right, y1: y(low + (high - low) * part), y2: y(low + (high - low) * part), stroke: 'rgba(255,255,255,.08)'})); });
    var path = Array.from(points, function (point, index) { return (index ? 'L' : 'M') + x(index) + ' ' + y(point.value); }).join('');
    add(chart, svg('path', {d: path + 'L' + x(points.length - 1) + ' ' + y(low) + 'L' + x(0) + ' ' + y(low) + 'Z', fill: '#ff8a4c', opacity: 0.1}));
    add(chart, svg('path', {d: path, fill: 'none', stroke: '#ff8a4c', 'stroke-width': 2, 'stroke-linejoin': 'round', 'stroke-linecap': 'round'}));
    points.forEach(function (point, index) {
      if (index === 0 || index === points.length - 1 || points.length <= 6) {
        var tick = svg('text', {x: x(index), y: height - 6, 'text-anchor': index === 0 ? 'start' : index === points.length - 1 ? 'end' : 'middle'});
        tick.textContent = point.label;
        add(chart, tick);
      }
    });
    var last = points[points.length - 1];
    add(chart, svg('circle', {cx: x(points.length - 1), cy: y(last.value), r: 5, fill: '#ff8a4c', stroke: '#14161c', 'stroke-width': 2}));
    var label = svg('text', {x: x(points.length - 1) + 10, y: y(last.value) + 4, 'class': 'lab'});
    label.textContent = show(last.value, series.format);
    add(chart, label);
    var cross = svg('line', {y1: topEdge, y2: height - bottom, stroke: 'rgba(255,255,255,.4)', opacity: 0});
    add(chart, cross);
    points.forEach(function (point, index) {
      var step = (width - left - right) / (points.length - 1);
      var zone = svg('rect', {x: x(index) - step / 2, y: 0, width: step, height: height, fill: 'transparent', tabindex: 0});
      function on() { cross.setAttribute('x1', x(index)); cross.setAttribute('x2', x(index)); cross.setAttribute('opacity', 1); tip(zone, show(point.value, series.format), [series.label, point.label, (sources[series.source] || {}).tool]); }
      function off() { cross.setAttribute('opacity', 0); untip(); }
      zone.addEventListener('mouseenter', on); zone.addEventListener('focus', on);
      zone.addEventListener('mouseleave', off); zone.addEventListener('blur', off);
      add(chart, zone);
      proofs.push({label: series.label + ', ' + point.label, text: show(point.value, series.format), tool: (sources[series.source] || {}).tool || '', reads: (sources[series.source] || {}).reads || '', field: series.field || ''});
    });
    return add(card, chart);
  }
  function trend(order) {
    if (!(data.trend || []).length) return null;
    var node = section(order, WORDS.trend);
    var grid = el('div', 'two');
    data.trend.forEach(function (series) { add(grid, lineChart(series)); });
    add(node.body, grid);
    return node;
  }

  function platforms(order) {
    var list = data.platforms || [];
    if (!list.length) return null;
    var node = section(order, WORDS.gapTitle, WORDS.gapLead);
    var top = Math.max.apply(null, Array.from(list, function (row) { return Math.max(row.claimed, row.credited); })) || 1;
    var card = el('div', 'card');
    add(card, legend([[WORDS.claimed, '#8a8e95'], [WORDS.creditedBy, '#5fc3cf']]));
    list.forEach(function (row) {
      var item = el('div', 'comparison');
      var values = add(el('span'), figure(money(row.claimed), prop(row, 'name') + ', ' + WORDS.claimed, row.source, row.claimedField), document.createTextNode(' / '), figure(money(row.credited), prop(row, 'name') + ', ' + WORDS.creditedBy, row.source, row.creditedField));
      add(item, add(el('div', 'row'), add(el('span', 'label'), platformDot(row.platform), document.createTextNode(prop(row, 'name'))), values));
      [['share', row.claimed], ['share s', row.credited]].forEach(function (pair) {
        var bar = el('i', pair[0]);
        prop(bar, 'style').width = Math.max(0, pair[1]) / top * 100 + '%';
        add(item, bar);
      });
      add(card, item);
    });
    add(node.body, card);
    return node;
  }
  function reliability(order) {
    var list = data.reliability || [];
    if (!list.length) return null;
    var node = section(order, WORDS.rel);
    var grid = el('div', 'grid rel');
    list.forEach(function (item) {
      var origin = sources[item.source] || {};
      proofs.push({label: WORDS[item.level], text: item.text, tool: origin.tool || '', reads: origin.reads || '', field: ''});
      add(grid, add(el('div'), add(el('div', 't'), icon(item.level), document.createTextNode(WORDS[item.level])), el('p', '', item.text), el('span', 'sub', origin.tool || '')));
    });
    add(node.body, grid);
    return node;
  }

  function creativeHero() {
    var headline = data.creativeHeadline;
    if (!headline || !headline.sentence) return null;
    var left = add(el('div', 'rise'), add(el('div', 'kicker'), el('b', '', data.account), el('span', '', span(headline.period || data.period))), title(headline));
    if (headline.lead) add(left, el('p', 'lead', headline.lead));
    return add(el('header', 'hero'), add(el('div', 'wrap'), left));
  }
  function ticks(top) {
    var rough = top / 4;
    var power = Math.pow(10, Math.floor(Math.log(rough) / Math.LN10));
    var step = [1, 2, 2.5, 5, 10].filter(function (part) { return part * power >= rough; })[0] * power;
    var list = [];
    for (var value = 0; value <= top; value += step) list.push(value);
    return list;
  }
  function creativeMap(order) {
    var list = (data.creatives || []).filter(function (ad) { return ad.onMap !== false && isNumber(ad.spend) && isNumber(ad.roas); });
    if (list.length < 3) return null;
    var node = section(order, WORDS.mapTitle, WORDS.mapLead);
    var width = 1120, height = 380, left = 46, right = 26, topEdge = 20, bottom = 40;
    var maxSpend = Math.max.apply(null, Array.from(list, function (ad) { return ad.spend; })) * 1.06;
    var maxRoas = Math.max.apply(null, Array.from(list, function (ad) { return ad.roas; }).concat(isNumber(data.accountRoas) ? [data.accountRoas] : [])) * 1.12 || 1;
    function x(value) { return left + value / maxSpend * (width - left - right); }
    function y(value) { return height - bottom - value / maxRoas * (height - topEdge - bottom); }
    var chart = svg('svg', {viewBox: '0 0 ' + width + ' ' + height, width: '100%', role: 'img', 'aria-label': WORDS.mapTitle, style: 'min-width:640px'});
    ticks(maxRoas).forEach(function (value) {
      add(chart, svg('line', {x1: left, x2: width - right, y1: y(value), y2: y(value), stroke: 'rgba(255,255,255,.08)'}));
      var tick = svg('text', {x: left - 8, y: y(value) + 4, 'text-anchor': 'end'});
      tick.textContent = number(value, 1);
      add(chart, tick);
    });
    ticks(maxSpend).forEach(function (value) {
      var mark = svg('text', {x: x(value), y: height - 16, 'text-anchor': value === 0 ? 'start' : 'middle'});
      mark.textContent = money(value, 0);
      add(chart, mark);
    });
    if (isNumber(data.accountRoas)) {
      add(chart, svg('line', {x1: left, x2: width - right, y1: y(data.accountRoas), y2: y(data.accountRoas), stroke: 'rgba(255,255,255,.4)'}));
      var ref = svg('text', {x: width - right, y: y(data.accountRoas) - 6, 'text-anchor': 'end'});
      ref.textContent = WORDS.account + ' ' + show(data.accountRoas, 'ratio');
      add(chart, ref);
    }
    var taken = [];
    list.slice().sort(function (a, b) { return b.spend - a.spend; }).forEach(function (ad) {
      var strong = ad.tone === 'good';
      var dot = svg('circle', {cx: x(ad.spend), cy: y(ad.roas), r: 7, fill: strong ? '#5fc3cf' : ad.tone === 'bad' ? '#f87171' : '#a3a6ad', stroke: '#14161c', 'stroke-width': 2});
      var zone = svg('circle', {cx: x(ad.spend), cy: y(ad.roas), r: 18, fill: 'transparent', tabindex: 0});
      function on() { dot.setAttribute('r', 9); tip(zone, show(ad.roas, 'ratio') + ', ' + money(ad.spend), [prop(ad, 'name'), (sources[ad.source] || {}).tool, (sources[ad.source] || {}).reads]); }
      function off() { dot.setAttribute('r', 7); untip(); }
      zone.addEventListener('mouseenter', on); zone.addEventListener('focus', on);
      zone.addEventListener('mouseleave', off); zone.addEventListener('blur', off);
      add(chart, dot);
      var clear = taken.every(function (other) { return Math.abs(other[0] - x(ad.spend)) > 190 || Math.abs(other[1] - y(ad.roas)) > 18; });
      if (clear && taken.length < 5) {
        var flip = x(ad.spend) > width - 260;
        var label = svg('text', {x: x(ad.spend) + (flip ? -13 : 13), y: y(ad.roas) + 4, 'text-anchor': flip ? 'end' : 'start', 'class': 'lab'});
        label.textContent = (ad.short || prop(ad, 'name')).slice(0, 30);
        add(chart, label);
        taken.push([x(ad.spend), y(ad.roas)]);
      }
      add(chart, zone);
    });
    var axis = svg('text', {x: left, y: 12});
    axis.textContent = WORDS.roas;
    add(chart, axis);
    var card = add(el('div', 'card'), add(el('div', 'scroll'), chart));
    add(node.body, card);
    return node;
  }
  function creativeCards(order) {
    var list = data.creatives || [];
    if (!list.length) return null;
    var node = section(order, WORDS.adsTitle);
    var grid = el('div', 'crea');
    list.forEach(function (ad) { add(grid, adCard(ad)); });
    add(node.body, grid);
    return node;
  }
  function adCard(ad) {
    var card = el('article', 'adcard');
    var art = el('div', {good: 'visual tone-good', bad: 'visual tone-bad', watch: 'visual tone-watch'}[ad.tone] || 'visual');
    add(art, add(el('strong'), isNumber(ad.roas) ? figure(show(ad.roas, 'ratio'), prop(ad, 'name') + ', ' + WORDS.roas, ad.source, 'attributed.roas') : document.createTextNode('-')));
    if (ad.verdict) add(art, chip(ad.verdict, ad.tone));
    var facts = el('dl');
    [[WORDS.spend, 'spend', 'money'], [WORDS.sales, 'sales', 'number'], [WORDS.cps, 'costPerSale', 'money'], [WORDS.freq, 'frequency', 'ratio'], [WORDS.ctr, 'ctr', 'percent'], [WORDS.platRoas, 'platformRoas', 'ratio']].forEach(function (item) {
      if (isNumber(ad[item[1]])) add(facts, fact(item[0], figure(show(ad[item[1]], item[2]), prop(ad, 'name') + ', ' + item[0], ad.source, item[1])));
    });
    var inner = add(el('div', 'inner'), add(el('h3', 'label'), platformDot(ad.platform), add(el('span'), document.createTextNode(ad.short || prop(ad, 'name')), el('span', 'sub', [ad.platformName || ad.platform, ad.format].filter(Boolean).join(', ')))), facts);
    if (ad.reason) add(inner, add(el('p', 'q', ad.reason), el('small', '', ad.verdictBy || '')));
    return add(card, art, inner);
  }
  function briefs(order) {
    var list = data.briefs || [];
    if (!list.length) return null;
    var node = section(order, WORDS.nextTitle);
    list.forEach(function (brief, index) {
      var card = el('article', 'brief');
      var left = add(el('div', 'l'), chip((index + 1) + (brief.format ? ' · ' + brief.format : ''), 'neutral'), el('div', 'hook', brief.hook), el('h3', '', brief.title));
      var right = el('div', 'r');
      if ((prop(brief, 'beats') || []).length) {
        var beats = el('ol', 'steps');
        prop(brief, 'beats').forEach(function (beat, place) { add(beats, add(el('li'), el('b', '', String(place + 1).padStart(2, '0')), document.createTextNode(beat))); });
        add(right, beats);
      }
      add(right, el('p', 'copy', brief.copy));
      var facts = el('dl');
      [[WORDS.isNew, brief.isNew], [WORDS.taken, brief.taken], [WORDS.judged, brief.judgedOn]].forEach(function (pair) { if (pair[1]) add(facts, fact(pair[0], document.createTextNode(pair[1]))); });
      var button = el('button', 'btn', WORDS.copyText);
      button.type = 'button';
      prop(button, 'style').marginTop = '18px';
      button.addEventListener('click', function () { copy([brief.hook].concat(prop(brief, 'beats') || [], [brief.copy]).join('\n'), button, WORDS.copyText); });
      proofs.push({label: brief.title, text: brief.hook, tool: (sources[brief.source] || {}).tool || '', reads: (sources[brief.source] || {}).reads || '', field: ''});
      add(node.body, add(card, left, add(right, facts, button)));
    });
    return node;
  }

  function proofView() {
    var node = section(1, WORDS.proof, WORDS.proofLead);
    var table = el('table');
    var head = el('tr');
    [WORDS.figure, WORDS.shown, WORDS.tool, WORDS.reads, WORDS.where].forEach(function (name) { var cell = el('th', '', name); cell.scope = 'col'; prop(cell, 'style').textAlign = 'left'; add(head, cell); });
    var body = el('tbody');
    proofs.forEach(function (proof) {
      var line = el('tr');
      [proof.label, proof.text, proof.tool, proof.reads, proof.field].forEach(function (text) { var cell = el('td', '', text); prop(cell, 'style').textAlign = 'left'; prop(cell, 'style').whiteSpace = 'normal'; add(line, cell); });
      add(body, line);
    });
    add(node.body, add(el('div', 'scroll'), add(table, add(el('thead'), head), body)));
    return node;
  }

  function view(id, builders) {
    var node = el('main', 'view');
    node.setAttribute('id', 'view-' + id);
    node.setAttribute('role', 'tabpanel');
    var order = 0;
    builders.forEach(function (build) {
      var part = build(order + 1);
      if (!part) return;
      if (part.tagName === 'SECTION') order += 1;
      add(node, part);
    });
    return node;
  }
  function tabs(views) {
    var list = el('div', 'tabs');
    list.setAttribute('role', 'tablist');
    function pick(id) {
      views.forEach(function (item) {
        item.node.classList.toggle('hidden', prop(item, 'id') !== id);
        item.button.setAttribute('aria-selected', String(prop(item, 'id') === id));
      });
      window.scrollTo(0, 0);
    }
    views.forEach(function (item) {
      item.button = el('button', '', prop(item, 'name'));
      item.button.type = 'button';
      item.button.setAttribute('role', 'tab');
      item.button.setAttribute('aria-controls', prop(item.node, 'id'));
      item.button.addEventListener('click', function () { pick(prop(item, 'id')); });
      add(list, item.button);
    });
    list.pick = pick;
    return list;
  }

  document.documentElement.lang = FR ? 'fr' : 'en';
  document.title = 'Metrikia, ' + data.account;
  var app = document.getElementById('app');
  var views = [
    {id: 'growth', name: WORDS.growth, node: view('growth', [hero, kpis, clients, actions, reliability, trend, campaigns, platforms])},
    {id: 'creative', name: WORDS.creative, node: view('creative', [creativeHero, creativeMap, creativeCards, briefs])}
  ].filter(function (item) { return item.node.children.length; });
  views.push({id: 'proof', name: WORDS.proof, node: view('proof', [proofView])});
  var bar = add(el('nav', 'brand'), el('div', 'wrap'));
  var list = tabs(views);
  add(bar.firstChild, add(el('span', 'mark'), cube(), document.createTextNode('Metrikia')), list);
  add(app, bar);
  views.forEach(function (item) { add(app, item.node); });
  var foot = el('div', 'wrap');
  add(foot, el('span', '', WORDS.readOn + ' ' + day(data.readOn)), data.checks ? el('span', 'ok', proofs.length + ' ' + WORDS.checks + ', ' + data.checks.crossChecks + ' ' + WORDS.cross) : chip(WORDS.unchecked, 'watch'));
  add(app, add(el('footer'), foot));
  list.pick(prop(data, 'open') === 'creative' && views.length > 2 ? 'creative' : prop(views[0], 'id'));
}());
</script>
</body>
</html>
```
