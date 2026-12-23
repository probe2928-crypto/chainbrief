/* Binance partner promo — banners + popup.
   Load: <script src="…/partner/promo.js" data-site="chainbrief|perpline" data-lang="en|zh" defer></script>
   Never runs on Korean pages (lang ko, /ko/ paths): Binance does not serve Korea and our KO editions stay clean.
   ChainBrief: home hero banner, rail 300×250, leaderboard on other pages, popup on first visit (again after 7 days).
   Perpline: banner above #venues, popup that rotates the featured exchange every 3 days (Binance first).
   Turn everything off: set window.BN_PROMO_OFF = true before this file, or remove the script tag. */
(function () {
  if (window.__bnPromo || window.BN_PROMO_OFF) return; window.__bnPromo = 1;
  var me = document.currentScript || document.querySelector('script[src*="partner/promo.js"]');
  var SITE = (me && me.getAttribute('data-site')) || '';
  var LANG = (me && me.getAttribute('data-lang')) || document.documentElement.lang || 'en';
  if (/^ko/i.test(LANG) || /\/ko(\/|$)/.test(location.pathname)) return;
  var ZH = /^zh/i.test(LANG);
  var DIR = me ? me.src.replace(/[?#].*$/, '').replace(/[^\/]*$/, '') : '';
  var REF = 'https://www.binance.com/register?ref=15579951';
  var BN = DIR + 'binance.png', MARK = DIR + 'mark.png';
  var path = location.pathname;
  function ls(k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { return null; } }
  function h(s) { var d = document.createElement('div'); d.innerHTML = s.trim(); return d.firstChild; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function link(href, cls, txt, place) { return '<a class="' + cls + '" href="' + href + '" target="_blank" rel="sponsored noopener"' + (place ? ' data-place="' + place + '"' : '') + '>' + txt + '</a>'; }

  var CSS = '.bnp,.bnp *{box-sizing:border-box}.bnp{--y:#F0B90B;--y2:#FCD535;--k:#0B0E11;--k2:#181A20;--k3:#2B3139;--t:#EAECEF;--m:#848E9C;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,"PingFang SC","Noto Sans SC","Microsoft YaHei",sans-serif;color:var(--t);line-height:1.35;-webkit-font-smoothing:antialiased}'
  + '.bnp a{text-decoration:none}.bnp h2,.bnp h3,.bnp h4,.bnp p,.bnp b,.bnp ul,.bnp li{font-family:inherit;text-transform:none}.bnp img{display:block;max-width:none}'
  + '.bnp-cta{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:46px;padding:0 22px;background:var(--y);color:#181A20!important;font-weight:700;font-size:15px;letter-spacing:.01em;border-radius:8px;white-space:nowrap;transition:background .15s,transform .15s}.bnp-cta:hover{background:var(--y2);transform:translateY(-1px)}'
  + '.bnp-eye{display:inline-flex;align-items:center;gap:8px;font-size:11px;font-weight:600;letter-spacing:.18em;text-transform:uppercase;color:var(--y)}.bnp-eye i{width:6px;height:6px;border-radius:50%;background:var(--y);box-shadow:0 0 0 4px rgba(240,185,11,.18)}'
  + '.bnp-fine{font-size:11.5px;color:var(--m)}'
  + '.bnp-lock{display:flex;align-items:center;gap:14px}.bnp-lock .mk{width:44px;height:44px;border-radius:10px;object-fit:cover}.bnp-lock .x{color:var(--m);font-size:18px;font-weight:300}.bnp-lock .bn{height:22px;width:auto}'
  + '.bnp-wm{font-family:var(--f-display,var(--display,"Bodoni Moda",Didot,Georgia,serif));font-weight:500;letter-spacing:.3em;font-size:15px;color:#fff;text-transform:uppercase}.bnp-pl .bnp-wm{font-family:var(--sans,"Jost",Futura,system-ui,sans-serif);letter-spacing:.42em}'
  /* hero */
  + '.bnp-hero{position:relative;overflow:hidden;background:radial-gradient(120% 140% at 100% 0,#2a2410 0,rgba(11,14,17,0) 55%),linear-gradient(135deg,#0B0E11 0,#14171C 100%);border-radius:14px;margin:28px 0 8px;border:1px solid #23272E}'
  + '.bnp-hero .in{position:relative;z-index:1;display:grid;grid-template-columns:1.25fr 1fr;gap:32px;align-items:center;padding:44px 48px;min-height:300px}'
  + '.bnp-hero h2{margin:16px 0 12px;font-size:clamp(30px,4.2vw,52px);line-height:1.04;font-weight:800;letter-spacing:-.025em;color:#fff}.bnp-hero h2 em{font-style:normal;color:var(--y);font-weight:300;margin:0 .12em}'
  + '.bnp-hero p{margin:0 0 24px;font-size:17px;color:#B7BDC6;max-width:460px}.bnp-hero .row{display:flex;flex-wrap:wrap;align-items:center;gap:12px 18px}'
  + '.bnp-hero .card{justify-self:end;width:100%;max-width:380px;padding:28px;border-radius:14px;background:rgba(255,255,255,.035);border:1px solid rgba(255,255,255,.08);backdrop-filter:blur(6px);display:grid;gap:18px;justify-items:center;text-align:center}'
  + '.bnp-hero .card .top{display:flex;align-items:center;gap:12px}.bnp-hero .card .mk{width:56px;height:56px;border-radius:12px}.bnp-hero .card .x{color:var(--y);font-size:22px;font-weight:300}.bnp-hero .card .bn{width:100%;max-width:250px;height:auto}.bnp-hero .card small{font-size:10.5px;letter-spacing:.24em;text-transform:uppercase;color:var(--m)}'
  + '.bnp-hero svg.cd{position:absolute;right:-20px;bottom:-10px;width:62%;height:auto;opacity:.22;z-index:0;pointer-events:none}'
  + '@media (max-width:760px){.bnp-hero .in{grid-template-columns:1fr;padding:30px 22px;gap:22px}.bnp-hero .card{justify-self:stretch;max-width:none;padding:20px}.bnp-hero p{font-size:15.5px}}'
  /* rect 300x250 */
  + '.bnp-rect{display:flex;flex-direction:column;justify-content:space-between;width:100%;max-width:300px;min-height:250px;padding:20px;border-radius:12px;background:linear-gradient(160deg,#181A20 0,#0B0E11 100%);border:1px solid #2B3139;position:relative;overflow:hidden}'
  + '.bnp-rect:before{content:"";position:absolute;right:-60px;top:-60px;width:180px;height:180px;border-radius:50%;background:radial-gradient(circle,rgba(240,185,11,.28),rgba(240,185,11,0) 70%)}'
  + '.bnp-rect h3{margin:14px 0 6px;font-size:22px;line-height:1.15;font-weight:800;color:#fff;letter-spacing:-.015em}.bnp-rect p{margin:0;font-size:13px;color:var(--m)}.bnp-rect .bnp-cta{width:100%;margin-top:16px;min-height:42px;font-size:14px}'
  /* leaderboard 728x90 / mobile 320x100 */
  + '.bnp-lead{display:flex;align-items:center;gap:20px;width:100%;max-width:728px;min-height:90px;margin:24px auto;padding:14px 18px;border-radius:12px;background:linear-gradient(90deg,#0B0E11 0,#1b1d22 60%,#2a2410 100%);border:1px solid #2B3139}'
  + '.bnp-lead .tx{flex:1;min-width:0}.bnp-lead b{display:block;font-size:17px;font-weight:800;color:#fff;letter-spacing:-.01em}.bnp-lead span{font-size:12.5px;color:var(--m)}.bnp-lead .bnp-cta{min-height:40px;padding:0 16px;font-size:13.5px}'
  + '@media (max-width:640px){.bnp-lead{flex-wrap:wrap;max-width:360px;gap:10px 14px;padding:12px 14px}.bnp-lead .tx{flex-basis:100%;order:2}.bnp-lead .bnp-lock{order:1}.bnp-lead .bnp-cta{order:3;width:100%}}'
  /* perpline strip */
  + '.bnp-strip{display:grid;grid-template-columns:280px 1fr auto;align-items:stretch;max-width:1180px;margin:40px auto;border-radius:14px;overflow:hidden;background:#0B0E11;border:1px solid #23272E}'
  + '.bnp-strip .yl{background:var(--y);color:#181A20;padding:26px 24px;display:flex;flex-direction:column;justify-content:space-between;gap:18px}.bnp-strip .yl small{font-size:10.5px;font-weight:700;letter-spacing:.22em;text-transform:uppercase}.bnp-strip .yl .bn{width:200px;height:auto;filter:brightness(0) saturate(100%)}.bnp-strip .yl .on{display:flex;align-items:center;gap:10px;font-size:10.5px;font-weight:700;letter-spacing:.22em;text-transform:uppercase}.bnp-strip .yl .on img{width:28px;height:28px;border-radius:50%}'
  + '.bnp-strip .mid{padding:28px 32px;display:flex;flex-direction:column;justify-content:center;gap:12px}.bnp-strip h3{margin:0;font-size:clamp(22px,2.6vw,32px);line-height:1.1;font-weight:800;color:#fff;letter-spacing:-.02em}.bnp-strip h3 span{color:var(--y)}'
  + '.bnp-strip .chips{display:flex;flex-wrap:wrap;gap:8px}.bnp-strip .chips span{font-size:12px;color:#B7BDC6;border:1px solid #2B3139;border-radius:999px;padding:5px 11px}'
  + '.bnp-strip .act{padding:28px 32px 28px 0;display:flex;flex-direction:column;justify-content:center;align-items:flex-start;gap:8px}'
  + '@media (max-width:860px){.bnp-strip{grid-template-columns:1fr;margin:28px 16px}.bnp-strip .yl{flex-direction:row;align-items:center;flex-wrap:wrap;padding:18px 20px}.bnp-strip .yl .bn{width:150px}.bnp-strip .mid{padding:22px 20px 8px}.bnp-strip .act{padding:12px 20px 22px}.bnp-strip .act .bnp-cta{width:100%}}'
  /* popup */
  + '.bnp-ov{position:fixed;inset:0;z-index:2147483000;background:rgba(5,6,8,.62);backdrop-filter:blur(3px);display:flex;align-items:center;justify-content:center;padding:18px;opacity:0;transition:opacity .25s}.bnp-ov.on{opacity:1}'
  + '.bnp-pop{position:relative;width:100%;max-width:440px;max-height:calc(100vh - 36px);overflow:auto;border-radius:16px;background:#181A20;border:1px solid #2B3139;box-shadow:0 30px 80px rgba(0,0,0,.5);transform:translateY(14px) scale(.98);transition:transform .3s cubic-bezier(.2,.8,.2,1)}.bnp-ov.on .bnp-pop{transform:none}'
  + '.bnp-pop .hd{background:var(--y);color:#181A20;padding:22px 24px 20px;position:relative;overflow:hidden}.bnp-pop .hd:after{content:"";position:absolute;right:-40px;bottom:-70px;width:200px;height:200px;border-radius:50%;border:28px solid rgba(255,255,255,.18)}'
  + '.bnp-pop .hd .tg{padding-right:40px;display:flex;align-items:center;gap:10px;font-size:10.5px;font-weight:700;letter-spacing:.2em;text-transform:uppercase}.bnp-pop .hd .tg img{width:30px;height:30px;border-radius:8px}.bnp-pop .hd h4{margin:12px 0 0;font-size:25px;line-height:1.1;font-weight:800;letter-spacing:-.02em;position:relative;z-index:1}'
  + '.bnp-pop .bd{padding:22px 24px 20px}.bnp-pop .lg{display:flex;align-items:center;justify-content:center;height:84px;border-radius:12px;background:#0B0E11;border:1px solid #2B3139;margin-bottom:18px}.bnp-pop .lg .bn{height:30px;width:auto}.bnp-pop .lg .ex{width:46px;height:46px;border-radius:12px;margin-right:12px}.bnp-pop .lg b{font-size:22px;color:#fff;font-weight:800;letter-spacing:-.01em}'
  + '.bnp-pop .t{margin:0 0 14px;font-size:19px;line-height:1.3;font-weight:700;color:#fff}.bnp-pop .t span{color:var(--y)}'
  + '.bnp-pop ul{list-style:none;margin:0 0 20px;padding:0;display:grid;gap:9px}.bnp-pop li{display:flex;gap:10px;font-size:14px;color:#B7BDC6}.bnp-pop li:before{content:"";flex:none;width:16px;height:16px;margin-top:2px;border-radius:50%;background:var(--y) url("data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 16 16%27%3E%3Cpath d=%27M4.5 8.2l2.3 2.3 4.7-4.9%27 fill=%27none%27 stroke=%27%23181A20%27 stroke-width=%272%27/%3E%3C/svg%3E") center/16px no-repeat}'
  + '.bnp-pop .bnp-cta{width:100%;min-height:50px;font-size:16px}.bnp-pop .ft{display:flex;justify-content:space-between;align-items:center;gap:10px;margin-top:14px}.bnp-pop .ft button{font:inherit;font-size:13px;color:var(--m);background:none;border:0;padding:6px 0;cursor:pointer;text-decoration:underline;text-underline-offset:3px}.bnp-pop .ft a{font-size:13px;color:#B7BDC6;text-decoration:underline;text-underline-offset:3px}'
  + '.bnp-pop .cl{position:absolute;top:10px;right:10px;z-index:2;width:36px;height:36px;border-radius:50%;border:0;background:rgba(24,26,32,.14);color:#181A20;font-size:22px;line-height:1;cursor:pointer}.bnp-pop .cl:hover{background:rgba(24,26,32,.26)}'
  + '.bnp-pop .fine{display:block;margin-top:12px;font-size:11px;color:#5E6673;text-align:center}'
  + '@media (prefers-reduced-motion:reduce){.bnp-ov,.bnp-pop,.bnp-cta{transition:none}}';

  function addCss() { if (document.getElementById('bnp-css')) return; var s = document.createElement('style'); s.id = 'bnp-css'; s.textContent = CSS; document.head.appendChild(s); }
  var CANDLES = '<svg class="cd" viewBox="0 0 600 260" aria-hidden="true"><g fill="none" stroke="#F0B90B" stroke-width="2">' + (function () { var o = '', x, y, hh, up, v = [150, 140, 155, 128, 120, 132, 104, 96, 110, 84, 72, 86, 60, 48, 56, 34]; for (var i = 0; i < v.length; i++) { x = 20 + i * 37; y = v[i]; hh = 18 + (i * 7) % 22; up = i % 3 !== 1; o += '<line x1="' + x + '" y1="' + (y - 18) + '" x2="' + x + '" y2="' + (y + hh + 18) + '"/><rect x="' + (x - 8) + '" y="' + y + '" width="16" height="' + hh + '" fill="' + (up ? '#F0B90B' : 'none') + '"/>'; } return o; })() + '</g><polyline fill="none" stroke="#F0B90B" stroke-width="3" points="20,190 120,170 220,150 320,120 420,95 520,60 600,40"/></svg>';

  /* ---------------- copy ---------------- */
  var T = ZH ? {
    eye: '合作伙伴 · 2026', hero: '链报 <em>×</em> 币安', heroP: '在链报读懂市场，在币安交易。符合条件的新用户完成任务，最高可领取价值 19,800 美元的奖励券。',
    cta: '注册币安', fine: '符合条件的新用户 · 需完成任务 · 部分地区不可用 · 交易有风险', partner: '合作伙伴',
    rectH: '新用户最高<br>$19,800 奖励', rectP: '通过链报合作链接注册币安，完成任务领取奖励券。',
    leadB: '链报 × 币安 合作伙伴', leadS: '新用户完成任务最高可领 $19,800 奖励券。',
    popTag: '新合作 · 链报 × 币安', popH: '链报现已与币安合作', popT: '新用户最高可领 <span>$19,800 奖励券</span>', later: '稍后再说',
    pts: ['首批任务最高 $100，完成认证后解锁更多', '在奖励中心完成任务并领取奖励券', '现货与合约，一个账户完成'],
    wm: 'CHAINBRIEF'
  } : {
    eye: 'Partner · 2026', hero: 'ChainBrief <em>×</em> Binance', heroP: 'Read the market on ChainBrief. Trade it on Binance. Eligible new users can unlock up to $19,800 in reward vouchers by completing tasks in the Rewards Hub.',
    cta: 'Join Binance', fine: 'Eligible new users · Tasks required · Not available in all regions · Crypto trading involves risk', partner: 'Partner',
    rectH: 'Up to $19,800<br>for new users.', rectP: 'Sign up through ChainBrief and unlock Binance reward vouchers by completing tasks.',
    leadB: 'ChainBrief × Binance', leadS: 'New users can unlock up to $19,800 in reward vouchers.',
    popTag: 'New · ChainBrief × Binance', popH: 'ChainBrief is now partnered with Binance', popT: 'New to Binance? Unlock up to <span>$19,800 in reward vouchers</span>.', later: 'Maybe later',
    pts: ['First tasks pay up to $100, more after you verify your account', 'Complete tasks and claim vouchers in the Rewards Hub', 'Spot and futures in one account'],
    wm: 'CHAINBRIEF'
  };
  var lockSmall = '<div class="bnp-lock"><img class="mk" src="' + MARK + '" alt="ChainBrief" width="44" height="44"><span class="x">×</span><img class="bn" src="' + BN + '" alt="Binance" height="22"></div>';

  /* ---------------- popup engine ---------------- */
  function popup(html, onClose) {
    var ov = h('<div class="bnp bnp-ov" role="dialog" aria-modal="true" aria-label="Binance">' + html + '</div>');
    document.body.appendChild(ov); var prev = document.activeElement;
    requestAnimationFrame(function () { ov.classList.add('on'); var c = ov.querySelector('.bnp-cta'); if (c) try { c.focus({ preventScroll: true }); } catch (e) {} });
    function close(why) { ov.classList.remove('on'); setTimeout(function () { ov.remove(); }, 260); document.removeEventListener('keydown', key); if (onClose) onClose(why); if (prev && prev.focus) try { prev.focus({ preventScroll: true }); } catch (e) {} }
    function key(e) { if (e.key === 'Escape') close('esc'); }
    document.addEventListener('keydown', key);
    ov.addEventListener('click', function (e) { if (e.target === ov) close('bg'); var b = e.target.closest && e.target.closest('[data-x]'); if (b) close(b.getAttribute('data-x')); if (e.target.closest && e.target.closest('.bnp-cta')) setTimeout(function () { close('cta'); }, 60); });
  }
  function adClean() { return document.documentElement.classList.contains('adclean') || /[?&]nopop=1/.test(location.search) || navigator.webdriver; }

  /* ================= ChainBrief ================= */
  function chainbrief() {
    var isHome = /\/(en|zh)\/(index\.html)?$/.test(path);
    // 1) home hero — above the wire grid
    if (isHome) {
      var anchor = document.querySelector('.wrap:has(> main.grid)') || document.querySelector('main');
      if (anchor) {
        var hero = h('<div class="wrap bnp-wrap"><section class="bnp bnp-hero" aria-label="Binance partner"><div class="in"><div><span class="bnp-eye"><i></i>' + T.eye + '</span><h2>' + T.hero + '</h2><p>' + T.heroP + '</p><div class="row">' + link(REF, 'bnp-cta', T.cta + ' →', 'bn_cb_hero') + '<span class="bnp-fine">' + T.fine + '</span></div></div>'
          + '<div class="card"><div class="top"><img class="mk" src="' + MARK + '" alt="ChainBrief" width="56" height="56"><span class="bnp-wm">' + T.wm + '</span></div><span class="x" style="color:#F0B90B;font-size:22px;font-weight:300">×</span><img class="bn" src="' + BN + '" alt="Binance" width="250"><small>' + T.partner + ' · 2026</small></div></div>' + CANDLES + '</section></div>');
        anchor.parentNode.insertBefore(hero, anchor);
      }
    }
    // 2) rail 300×250 — top of the first sidebar
    var rail = document.querySelector('aside.rail');
    if (rail) rail.insertBefore(h('<div class="bnp" style="min-width:0">' + '<a class="bnp-rect" href="' + REF + '" target="_blank" rel="sponsored noopener" data-place="bn_cb_rail">' + lockSmall + '<div><h3>' + T.rectH + '</h3><p>' + T.rectP + '</p></div><span class="bnp-cta">' + T.cta + ' →</span></a></div>'), rail.firstChild);
    // 3) leaderboard on non-home pages (articles, archives) — top of main content
    if (!isHome) {
      var art = document.querySelector('main article'), col = document.querySelector('main .col') || document.querySelector('main');
      var lead = h('<div class="bnp" style="width:100%"><div class="bnp-lead">' + lockSmall + '<div class="tx"><b>' + T.leadB + '</b><span>' + T.leadS + '</span></div>' + link(REF, 'bnp-cta', T.cta + ' →', 'bn_cb_lead') + '</div></div>');
      if (art) art.appendChild(lead); else if (col) col.insertBefore(lead, col.firstChild);
    }
    // 4) popup — first visit, then again after 7 days
    var K = 'cb_bn_pop', last = +ls(K) || 0;
    if (!adClean() && Date.now() - last > 7 * 864e5) setTimeout(function () {
      ls(K, String(Date.now()));
      popup('<div class="bnp-pop"><button class="cl" data-x="x" aria-label="Close">×</button><div class="hd"><span class="tg"><img src="' + MARK + '" alt="">' + T.popTag + '</span><h4>' + T.popH + '</h4></div><div class="bd"><div class="lg"><img class="bn" src="' + BN + '" alt="Binance"></div><p class="t">' + T.popT + '</p><ul>' + T.pts.map(function (p) { return '<li>' + p + '</li>'; }).join('') + '</ul>' + link(REF, 'bnp-cta', T.cta + ' →', 'bn_cb_pop') + '<div class="ft"><button type="button" data-x="later">' + T.later + '</button></div><span class="fine">' + T.fine + '</span></div></div>');
    }, 2500);
  }

  /* ================= Perpline ================= */
  var CG = 'https://coin-images.coingecko.com/markets/images/';
  var ROT = [
    { s: 'binance', n: 'Binance', href: REF },
    { s: 'btcc', n: 'BTCC', r: 60, href: 'https://partner.btcc.com/kr/c/DDHOR6', img: CG + '12/large/BTCC-LogoOnly_200x200.png' },
    { s: 'blofin', n: 'BloFin', r: 55, href: 'https://blofin.com/register?breferral_code=9mqzvd', img: CG + '1645/large/blofin_logo.jpeg' },
    { s: 'bitunix', n: 'Bitunix', r: 55, href: 'https://www.bitunix.com/register?vipCode=Lbya', img: CG + '1185/large/APP_icon_1024.png' },
    { s: 'deepcoin', n: 'Deepcoin', r: 55, href: 'https://s.deepcoin.com/jdhaafj', img: CG + '1005/large/deepcoin.jpeg' },
    { s: 'gate', n: 'Gate', r: 50, href: 'https://www.gate.com/share/vfffufhw', img: CG + '60/large/Frame_1.png' },
    { s: 'bitget', n: 'Bitget', r: 40, href: 'https://partner.bitget.com/bg/UN4442', img: CG + '540/large/2023-07-25_21.47.43.jpg' },
    { s: 'bingx', n: 'BingX', r: 45, href: 'https://bingx.com/invite/8PFSGN/', img: CG + '812/large/YtFwQwJr_400x400.jpg' },
    { s: 'biconomy', n: 'Biconomy', r: 60, href: 'https://www.biconomy.com/sign-up?r_user_id=W999H2024', img: CG + '633/large/logo_B._200x200.png' },
    { s: 'orangex', n: 'OrangeX', r: 50, href: 'https://www.orangex.com/register?i=4htatgs2', img: CG + '1272/large/Subtract.png' }
  ];
  var START = Date.UTC(2026, 11, 11, 0, 0, 0) - 9 * 36e5;           // 11 Dec 2026 00:00 KST — slot 0 = Binance
  function slot() { var n = Math.floor((Date.now() - START) / (3 * 864e5)); return n < 0 ? 0 : n; }
  function root() { var m = path.match(/^(.*?\/)(exchanges|guides|promos|event|ads)\//); return m ? m[1] : path.replace(/[^\/]*$/, ''); }

  function perpline() {
    var plIcon = MARK;
    // 1) strip banner above the exchange list (home), else above the footer-ish end of main
    var venues = document.getElementById('venues');
    var isHome = !!venues;
    var strip = h('<div class="bnp bnp-pl"><div class="bnp-strip" data-place="bn_pl_strip"><div class="yl"><small>Featured exchange</small><img class="bn" src="' + BN + '" alt="Binance" width="200"><span class="on"><img src="' + plIcon + '" alt="">On Perpline</span></div>'
      + '<div class="mid"><h3>Trade futures on Binance — <span>open your account through Perpline.</span></h3><div class="chips"><span>Spot + futures</span><span>Welcome rewards for new users</span><span>One of the largest exchanges by volume</span></div></div>'
      + '<div class="act">' + link(REF, 'bnp-cta', 'Open Binance account →', 'bn_pl_strip') + '<span class="bnp-fine">Not available in all regions · Trading involves risk</span></div></div></div>');
    if (venues) venues.parentNode.insertBefore(strip, venues);
    else { var m = document.querySelector('main'); if (m && /\/(exchanges|guides)\//.test(path)) m.appendChild(strip); }

    // 2) rotating popup — one featured exchange per 3-day slot, shown once per slot
    var n = slot(), ex = ROT[n % ROT.length], K = 'pl_spot_pop';
    if (adClean() || ls(K) === String(n)) return;
    setTimeout(function () {
      if (document.getElementById('gBar') && !document.getElementById('gBar').hidden) return;  // don't stack on the rebate bar
      ls(K, String(n));
      var isBn = ex.s === 'binance';
      var logo = isBn ? '<img class="bn" src="' + BN + '" alt="Binance">' : '<img class="ex" src="' + ex.img + '" alt=""><b>' + ex.n + '</b>';
      var t = isBn ? 'New to Binance? Open your account <span>through Perpline</span>.' : ex.n + ': get up to <span>' + ex.r + '% of your fees back</span>.';
      var pts = isBn ? ['Spot and futures in one account', 'Unlock welcome rewards by completing tasks in the Rewards Hub', 'Compare rebates across 11 more exchanges on Perpline']
        : ['Rebate paid every Monday in USDT', 'Sign up through Perpline, then send us your UID on Telegram', 'Same exchange fees — the rebate is on top'];
      var more = isBn ? '<a href="' + root() + '#venues" data-x="more">Compare exchanges</a>' : '<a href="' + root() + 'exchanges/' + ex.s + '.html">Read the ' + esc(ex.n) + ' review</a>';
      popup('<div class="bnp-pop"><button class="cl" data-x="x" aria-label="Close">×</button><div class="hd"><span class="tg"><img src="' + plIcon + '" alt="">Perpline · Exchange spotlight</span><h4>' + (isBn ? 'Featured: Binance' : 'Featured: ' + esc(ex.n)) + '</h4></div><div class="bd"><div class="lg">' + logo + '</div><p class="t">' + t + '</p><ul>' + pts.map(function (p) { return '<li>' + p + '</li>'; }).join('') + '</ul>'
        + link(ex.href, 'bnp-cta', 'Open ' + esc(ex.n) + ' account →', 'bn_pl_pop_' + ex.s) + '<div class="ft"><button type="button" data-x="3d">Don’t show for 3 days</button>' + more + '</div><span class="fine">Not available in all regions · Trading involves risk</span></div></div>');
    }, 3000);
  }

  function run() { addCss(); try { if (SITE === 'chainbrief') chainbrief(); else if (SITE === 'perpline') perpline(); } catch (e) { if (window.console) console.warn('bn promo', e); } }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', run); else run();
})();
