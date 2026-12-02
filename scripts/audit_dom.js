// Executed in Chromium for each page and viewport. Never shipped to the site.
() => {
  const findings = [];
  const report = (rule, el, detail) => findings.push({rule, element: el.tagName.toLowerCase() + (el.id ? '#' + el.id : ''), detail});
  const rgba = value => {
    const c = document.createElement('canvas').getContext('2d');
    c.fillStyle = value;
    c.fillRect(0, 0, 1, 1);
    return Array.from(c.getImageData(0, 0, 1, 1).data).map((n, i) => i === 3 ? n / 255 : n);
  };
  const over = (a, b) => {
    const alpha = a[3] + b[3] * (1 - a[3]);
    return [0, 1, 2].map(i => (a[i] * a[3] + b[i] * b[3] * (1-a[3])) / (alpha || 1)).concat(alpha);
  };
  const lum = c => c.slice(0, 3).map(v => {v /= 255; return v <= .04045 ? v / 12.92 : ((v+.055)/1.055)**2.4;}).reduce((s,v,i) => s + v * [.2126,.7152,.0722][i], 0);
  const ratio = (a,b) => (Math.max(lum(a),lum(b))+.05)/(Math.min(lum(a),lum(b))+.05);
  const tint = c => {
    const [r,g,b,a] = c;
    return a > 0 && Math.min(r,g,b) >= 235 && Math.max(r,g,b) < 255;
  };
  const accent = c => c[3] > 0 && Math.max(...c.slice(0,3))-Math.min(...c.slice(0,3)) > 18;
  const visible = el => {
    if (!el.checkVisibility({checkOpacity: true, checkVisibilityCSS: true})) return false;
    const r = el.getBoundingClientRect();
    return r.width > 0 && r.height > 0 && r.right > 0 && r.bottom > 0;
  };
  const elements = [...document.querySelectorAll('body *')].filter(visible);
  const leak = /\/home\/|C:\\Users|\\\\wsl|\.(?:md|json|py)\b|\b(?:AGENTS|STATUS)\b|visual_design|palettes|scratch|raw_backup/i;
  for (const el of document.querySelectorAll('*')) {
    for (const attr of el.attributes) {
      if (leak.test(attr.value)) report('internal-leak', el, attr.value.slice(0,200));
    }
  }
  // CSSOM resolves named/rgb/hsl colors and shorthand declarations, including
  // unused selectors and inactive media rules, through the actual browser.
  const inspectRules = rules => {
    for (const rule of rules) {
      if (rule.cssRules) inspectRules(rule.cssRules);
      if (!rule.style) continue;
      const probe = document.createElement('div');
      probe.style.cssText = rule.style.cssText;
      document.body.append(probe);
      const s = getComputedStyle(probe);
      if (tint(rgba(s.backgroundColor))) report('css-milky-background', probe, rule.cssText);
      if (parseFloat(s.borderLeftWidth) >= 2 && s.borderLeftStyle !== 'none' && accent(rgba(s.borderLeftColor))) report('css-accent-left-border', probe, rule.cssText);
      if (s.backgroundImage.includes('gradient') && (s.backgroundImage.match(/rgba?\([^)]+\)/g) || []).some(c => {const [r,g,b] = rgba(c); return b > g * 1.1 && r > g * 1.1 && b > 65;})) report('css-purple-gradient', probe, rule.cssText);
      probe.remove();
    }
  };
  for (const sheet of document.styleSheets) inspectRules(sheet.cssRules);
  inspectRules([...document.querySelectorAll('[style]')].map(el => ({style: el.style, cssText: el.getAttribute('style')})));
  for (const el of [document.documentElement, document.body, ...elements]) {
    const s = getComputedStyle(el), bg = rgba(s.backgroundColor);
    if (tint(bg)) report('milky-background', el, s.backgroundColor);
    if (parseFloat(s.borderLeftWidth) >= 2 && s.borderLeftStyle !== 'none' && accent(rgba(s.borderLeftColor))) report('accent-left-border', el, `${s.borderLeftWidth} ${s.borderLeftColor}`);
    if (s.backgroundImage.includes('gradient')) {
      const colors = s.backgroundImage.match(/rgba?\([^)]+\)/g) || [];
      if (colors.some(c => {const [r,g,b] = rgba(c); return b > g * 1.1 && r > g * 1.1 && b > 65;})) report('purple-gradient', el, s.backgroundImage);
    }
    const card = node => {const cs = getComputedStyle(node); return parseFloat(cs.borderRadius) >= 8 && (cs.boxShadow !== 'none' || parseFloat(cs.borderWidth) > 0);};
    if (card(el)) {
      for (let parent = el.parentElement; parent; parent = parent.parentElement) {
        if (card(parent)) { report('nested-cards', el, 'Rounded bordered/shadowed card within a card'); break; }
      }
    }
  }
  for (const heading of document.querySelectorAll('h1,h2,h3,h4,h5,h6')) {
    const tile = heading.previousElementSibling;
    if (!tile || !visible(tile)) continue;
    const s = getComputedStyle(tile), r = tile.getBoundingClientRect(), h = heading.getBoundingClientRect();
    if (r.width >= 20 && r.width <= 100 && r.height >= 20 && r.height <= 100 && Math.abs(r.width-r.height) <= 16 && parseFloat(s.borderRadius) >= 6 && h.top-r.bottom >= -2 && h.top-r.bottom <= 48 && (tile.querySelector('svg,img,i') || tile.textContent.trim().length <= 3)) report('heading-icon-tile', tile, 'Rounded icon tile immediately above heading');
  }
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  while (walker.nextNode()) {
    const node = walker.currentNode, el = node.parentElement;
    if (!node.textContent.trim() || ['SCRIPT','STYLE','NOSCRIPT'].includes(el.tagName) || !visible(el)) continue;
    const range = document.createRange(); range.selectNodeContents(node);
    if (![...range.getClientRects()].some(r => r.width && r.height && r.right > 0 && r.bottom > 0)) continue;
    const s = getComputedStyle(el), text = node.textContent.trim().slice(0,100);
    if (leak.test(node.textContent)) report('internal-leak', el, text);
    if (parseFloat(s.fontSize) < 12) report('small-text', el, `${s.fontSize}: ${text}`);
    // Paint the same ancestor backgrounds and opacity groups with and without text.
    let foreground = rgba(s.color), background = [0,0,0,0], uncertain = false;
    for (let ancestor = el; ancestor; ancestor = ancestor.parentElement) {
      const cs = getComputedStyle(ancestor), bg = rgba(cs.backgroundColor);
      if (cs.backgroundImage !== 'none' || cs.filter !== 'none' || cs.mixBlendMode !== 'normal' || cs.backgroundBlendMode !== 'normal' || cs.textShadow !== 'none') uncertain = true;
      foreground = over(foreground, bg); background = over(background, bg);
      foreground[3] *= Number(cs.opacity); background[3] *= Number(cs.opacity);
    }
    foreground = over(foreground, [255,255,255,1]); background = over(background,[255,255,255,1]);
    const contrast = ratio(foreground, background);
    if (uncertain) report('contrast-unverifiable', el, `Image/gradient/filter/blending/text-shadow requires review: ${text}`);
    if (contrast < 4.5) report('low-contrast', el, `${contrast.toFixed(2)}:1: ${text}`);
  }
  // Generated text must not evade the text-node scan.
  for (const el of elements) for (const pseudo of ['::before','::after']) {
    const s = getComputedStyle(el,pseudo);
    if (!['none','normal','""'].includes(s.content) && s.display !== 'none') report('generated-content-unverifiable', el, `${pseudo} ${s.content}`);
  }
  return findings;
}
