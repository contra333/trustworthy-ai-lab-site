// Executed in Chromium, never copied into the public site.
({pathPattern, contentPattern, internalNamePattern}) => {
  const findings = [];
  const report = (rule, el, detail) => findings.push({rule, element: el.tagName.toLowerCase() + (el.id ? '#' + el.id : ''), detail});
  const canvas = document.createElement('canvas').getContext('2d', {willReadFrequently: true});
  const colorCache = new Map();
  const rgba = value => {
    if (!colorCache.has(value)) {
      if (!CSS.supports('color', value)) throw new Error(`Unsupported color: ${value}`);
      canvas.clearRect(0, 0, 1, 1);
      canvas.fillStyle = value;
      canvas.fillRect(0, 0, 1, 1);
      colorCache.set(value, Array.from(canvas.getImageData(0, 0, 1, 1).data).map((n, i) => i === 3 ? n / 255 : n));
    }
    return [...colorCache.get(value)];
  };
  const over = (a, b) => {
    const alpha = a[3] + b[3] * (1 - a[3]);
    return [0, 1, 2].map(i => (a[i] * a[3] + b[i] * b[3] * (1-a[3])) / (alpha || 1)).concat(alpha);
  };
  const white = [255,255,255,1], dark = [17,19,21,1];
  const canonical = c => [white, dark].some(target => c.slice(0,3).every((v,i) => Math.abs(v-target[i]) <= 1));
  const accent = c => c[3] > 0 && Math.max(...c.slice(0,3))-Math.min(...c.slice(0,3)) > 18;
  const purple = c => {
    const [r,g,b] = c.slice(0,3).map(v => v/255), max = Math.max(r,g,b), min = Math.min(r,g,b), d = max-min;
    if (c[3] <= 0 || d === 0 || d/(max || 1) < .15) return false;
    let hue = max === r ? ((g-b)/d)%6 : max === g ? (b-r)/d+2 : (r-g)/d+4;
    hue = (hue*60+360)%360;
    return hue >= 250 && hue <= 330;
  };
  // Balanced scanning keeps modern nested color() syntax intact; names are
  // validated as colors rather than assuming every gradient word is a color.
  const colors = value => {
    const result = [];
    const token = /#[0-9a-f]{3,8}\b|\b(?:rgba?|hsla?|oklch|oklab|lab|lch|color)\(|\b[a-z]+\b/gi;
    let match;
    while ((match = token.exec(value))) {
      let candidate = match[0];
      if (candidate.endsWith('(')) {
        let depth = 1, end = token.lastIndex;
        while (end < value.length && depth) {if (value[end] === '(') depth++; if (value[end] === ')') depth--; end++;}
        candidate = value.slice(match.index,end); token.lastIndex = end;
      }
      if (CSS.supports('color',candidate)) result.push({token:candidate, color:rgba(candidate), start:match.index, end:token.lastIndex});
    }
    return result;
  };
  const split = value => {
    const result = []; let depth = 0, start = 0;
    for (let i=0; i<value.length; i++) {
      if (value[i] === '(') depth++;
      if (value[i] === ')') depth--;
      if (value[i] === ',' && depth === 0) {result.push(value.slice(start,i)); start=i+1;}
    }
    result.push(value.slice(start)); return result;
  };
  const gradientPaints = s => s.backgroundImage.includes('gradient') ? colors(s.backgroundImage).map(c => c.color) : [];
  const layerBackgrounds = el => {
    const s = getComputedStyle(el), base = rgba(s.backgroundColor), stops = gradientPaints(s);
    return stops.length ? stops.map(color => over(color,base)) : [base];
  };
  // Composite each opacity group before placing it on its parent's painted
  // background, so a translucent dark/teal panel cannot masquerade as canonical.
  const paint = (el, seed = [0,0,0,0]) => {
    let value = [...seed];
    for (let node = el; node; node = node.parentElement) {
      const s = getComputedStyle(node), backgrounds = layerBackgrounds(node);
      value = over(value, backgrounds[0]);
      value[3] *= Number(s.opacity);
    }
    return over(value, white);
  };
  const visible = el => {
    if (!el.checkVisibility({checkOpacity: true, checkVisibilityCSS: true})) return false;
    const r = el.getBoundingClientRect();
    return r.width > 0 && r.height > 0 && r.right > 0 && r.bottom > 0;
  };
  const elements = [...document.querySelectorAll('body *')].filter(visible);
  const github = value => {try {const u = new URL(value); return u.protocol === 'https:' && u.hostname === 'github.com';} catch {return false;}};
  const pathLeak = new RegExp(pathPattern,'i'), contentLeak = new RegExp(contentPattern,'i'), internalName = new RegExp(internalNamePattern,'i');
  const leak = (value, external = false) => {
    try {value = decodeURIComponent(value);} catch { /* Literal non-URL text. */ }
    return pathLeak.test(value) || internalName.test(value) || (!external && contentLeak.test(value));
  };
  for (const el of document.querySelectorAll('*')) for (const attr of el.attributes) {
    if (leak(attr.value, attr.name === 'href' && github(attr.value))) report('internal-leak', el, attr.value.slice(0,200));
  }
  const maxRadius = s => Math.max(...['TopLeft','TopRight','BottomLeft','BottomRight'].map(corner => parseFloat(s[`border${corner}Radius`]) || 0));
  const card = el => {
    const s = getComputedStyle(el);
    return maxRadius(s) >= 8 && (s.boxShadow !== 'none' || ['Top','Right','Bottom','Left'].some(edge => parseFloat(s[`border${edge}Width`]) > 0));
  };
  const backgroundException = el => {
    if (el.tagName === 'IMG') return true;
    const r = el.getBoundingClientRect();
    const control = el.matches('button,input[type="button"],input[type="submit"],[role="button"]');
    const badge = el.matches('[data-audit-background="badge"]') && el.textContent.trim().length <= 40 && r.width <= 160;
    return (control || badge) && r.width <= 240 && r.height <= 64;
  };
  const inspectBarsAndPurple = (s, el, prefix='') => {
    if (parseFloat(s.borderLeftWidth) >= 2 && s.borderLeftStyle !== 'none' && accent(rgba(s.borderLeftColor))) report(prefix+'accent-left-border',el,`${s.borderLeftWidth} ${s.borderLeftColor}`);
    for (const shadow of split(s.boxShadow)) {
      const shadowColors = colors(shadow), numeric = shadowColors.reduce((v,c) => v.replace(c.token,''),shadow).match(/-?(?:\d*\.)?\d+px/g) || [];
      if (/\binset\b/.test(shadow) && parseFloat(numeric[0]) > 0 && shadowColors.some(c => accent(c.color))) report(prefix+'inset-accent-bar',el,shadow);
    }
    const stops = gradientPaints(s);
    if (stops.some(purple)) report(prefix+'purple-gradient',el,s.backgroundImage);
    for (const image of split(s.backgroundImage)) {
      if (!/^(?:repeating-)?linear-gradient\(\s*(?:to right\b|90deg\b|0?\.25turn\b|100grad\b)/i.test(image.trim())) continue;
      const parts = split(image.slice(image.indexOf('(')+1,-1)).slice(1);
      if (!colors(parts[0] || '').some(c => accent(c.color))) continue;
      for (let i=0; i<parts.length-1; i++) {
        const left = colors(parts[i]), right = colors(parts[i+1]);
        // Strip color tokens while preserving stop units (px and %).
        const stop = (part, cs) => {let rest=part; for (const c of cs) rest=rest.replace(c.token,''); return rest.match(/(?:\d*\.)?\d+(?:px|%)/g)||[];};
        const l = stop(parts[i],left), r = stop(parts[i+1],right);
        if (l.length && r.length && l.at(-1) === r[0] && left.some(c => accent(c.color))) report(prefix+'gradient-accent-bar',el,image);
      }
    }
  };
  // Retain static CSSOM checks for dormant selectors/media rules. Canonical
  // background enforcement itself is applied to rendered semantic elements.
  const inspectRules = rules => {
    for (const rule of rules) {
      if (rule.cssRules) inspectRules(rule.cssRules);
      if (!rule.style) continue;
      const probe = document.createElement('div'); probe.style.cssText = rule.style.cssText;
      probe.style.setProperty('position','fixed','important'); document.body.append(probe);
      const s = getComputedStyle(probe), bg = rgba(s.backgroundColor);
      let matched = rule.owner ? [rule.owner] : [];
      if (rule.selectorText) {try {matched=[...document.querySelectorAll(rule.selectorText)].filter(node=>node!==probe);} catch { /* Non-selector CSS rules. */ }}
      const exempt = matched.length > 0 && matched.every(backgroundException);
      if (!exempt && bg[3] > 0 && bg.slice(0,3).every(c => c >= 230) && !canonical(bg)) report('css-milky-background',probe,rule.cssText);
      inspectBarsAndPurple(s,probe,'css-'); probe.remove();
    }
  };
  // Snapshot the actual elements before inserting stylesheet probes.
  for (const el of [document.documentElement, document.body, ...elements]) {
    const s = getComputedStyle(el);
    if (!backgroundException(el)) {
      if (s.backgroundImage.includes('url(')) report('background-unverifiable',el,s.backgroundImage);
      const gradientStops = gradientPaints(s);
      if (gradientStops.some(c=>c.some((v,i)=>Math.abs(v-gradientStops[0][i])>(i===3?1/255:1)))) report('background-unverifiable',el,'Nonconstant gradient requires pixel review; canonical stops do not prove canonical intermediate pixels');
      const ownPaints = layerBackgrounds(el);
      for (const bg of ownPaints) {
        if (bg[3] === 0) continue;
        // Start with this layer, then continue through ancestors without
        // compositing this element's alpha background a second time.
        const seed = [...bg]; seed[3] *= Number(s.opacity);
        const rendered = el.parentElement ? paint(el.parentElement,seed) : over(seed,white);
        if (!canonical(rendered)) report('milky-background',el,`${s.backgroundColor}; painted rgb(${rendered.slice(0,3).map(Math.round).join(',')})`);
      }
    }
    inspectBarsAndPurple(s,el);
    if (card(el)) for (let parent = el.parentElement; parent; parent = parent.parentElement) {
      if (card(parent)) {report('nested-cards',el,'Rounded bordered/shadowed card within a card'); break;}
    }
  }
  for (const heading of document.querySelectorAll('h1,h2,h3,h4,h5,h6')) {
    if (!visible(heading)) continue;
    const h = heading.getBoundingClientRect();
    for (const tile of elements) {
      if (tile === heading) continue;
      const s = getComputedStyle(tile), r = tile.getBoundingClientRect();
      if (r.width >= 20 && r.width <= 100 && r.height >= 20 && r.height <= 100 && Math.abs(r.width-r.height) <= 16 && maxRadius(s) >= 6 && h.top-r.bottom >= -2 && h.top-r.bottom <= 48 && r.right > h.left && r.left < h.right && (tile.querySelector('svg,img,i') || tile.textContent.trim().length <= 3)) report('heading-icon-tile',tile,'Rounded tile geometrically above heading within 48px');
    }
  }
  const scale = el => {
    if (el instanceof SVGGraphicsElement && el.getScreenCTM()) {
      const m = el.getScreenCTM(); return Math.min(Math.hypot(m.a,m.b),Math.hypot(m.c,m.d));
    }
    let factor = 1;
    for (let node=el; node; node=node.parentElement) {
      const s = getComputedStyle(node);
      if (s.transform !== 'none') {
        const m = new DOMMatrix(s.transform);
        factor *= Math.min(Math.hypot(m.m11,m.m12,m.m13),Math.hypot(m.m21,m.m22,m.m23));
      }
      factor *= parseFloat(s.zoom) || 1;
    }
    return factor;
  };
  const walker = document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);
  while (walker.nextNode()) {
    const node=walker.currentNode, el=node.parentElement;
    if (!node.textContent.trim() || ['script','style','noscript'].includes(el.tagName.toLowerCase()) || !visible(el)) continue;
    const range=document.createRange(); range.selectNodeContents(node);
    if (![...range.getClientRects()].some(r => r.width && r.height && r.right > 0 && r.bottom > 0)) continue;
    const s=getComputedStyle(el), text=node.textContent.trim().slice(0,100), link=el.closest('a');
    if (leak(node.textContent,link && github(link.getAttribute('href')))) report('internal-leak',el,text);
    const size=parseFloat(s.fontSize)*scale(el);
    if (size < 12-.01) report('small-text',el,`${size.toFixed(2)}px rendered (${s.fontSize} CSS): ${text}`);
    let color = el.closest('svg') ? s.fill : s.webkitTextFillColor || s.color;
    if (color === 'none') color='transparent';
    if (!CSS.supports('color',color)) {report('contrast-unverifiable',el,`Unsupported text paint ${color}`); continue;}
    const foreground=rgba(color);
    if (el.closest('svg')) foreground[3] *= Number(s.fillOpacity);
    let uncertain=false;
    for (let ancestor=el; ancestor; ancestor=ancestor.parentElement) {
      const cs=getComputedStyle(ancestor);
      if (cs.backgroundImage !== 'none' || cs.filter !== 'none' || cs.mixBlendMode !== 'normal' || cs.backgroundBlendMode !== 'normal' || cs.textShadow !== 'none') uncertain=true;
    }
    const lum=c => c.slice(0,3).map(v => {v/=255; return v<=.04045?v/12.92:((v+.055)/1.055)**2.4;}).reduce((sum,v,i)=>sum+v*[.2126,.7152,.0722][i],0);
    const a=lum(paint(el,foreground)), b=lum(paint(el));
    const contrast=(Math.max(a,b)+.05)/(Math.min(a,b)+.05);
    if (uncertain) report('contrast-unverifiable',el,`Image/gradient/filter/blending/text-shadow requires review: ${text}`);
    if (contrast < 4.5) report('low-contrast',el,`${contrast.toFixed(2)}:1: ${text}`);
  }
  for (const el of elements) for (const pseudo of ['::before','::after']) {
    const s=getComputedStyle(el,pseudo);
    if (s.content === 'none' || s.display === 'none') continue;
    const dimension=(value,total)=>value.endsWith('%')?parseFloat(value)*total/100:parseFloat(value);
    const r=el.getBoundingClientRect(), w=dimension(s.width,r.width), h=dimension(s.height,r.height);
    if (w>0 && w<=8 && h>=2*w && accent(rgba(s.backgroundColor))) report('pseudo-accent-bar',el,`${pseudo} ${w}x${h} ${s.backgroundColor}`);
    if (w>0 && h>0 && !backgroundException(el)) {
      const base=rgba(s.backgroundColor), stops=gradientPaints(s);
      if (stops.some(c=>c.some((v,i)=>Math.abs(v-stops[0][i])>(i===3?1/255:1)))) report('background-unverifiable',el,`${pseudo} nonconstant gradient requires pixel review`);
      for (const bg of stops.length ? stops.map(c=>over(c,base)) : [base]) {
        bg[3] *= Number(s.opacity);
        if (bg[3]>0 && !canonical(paint(el,bg))) report('milky-background',el,`${pseudo} noncanonical painted background`);
      }
    }
    inspectBarsAndPurple(s,el);
    if (!['normal','""'].includes(s.content)) report('generated-content-unverifiable',el,`${pseudo} ${s.content}`);
  }
  for (const sheet of document.styleSheets) inspectRules(sheet.cssRules);
  inspectRules([...document.querySelectorAll('[style]')].map(el=>({style:el.style,cssText:el.getAttribute('style'),owner:el})));
  return findings;
}
