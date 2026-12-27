/* part 2: hand-written SVG charts (no libraries) */
var SVGNS = 'http://www.w3.org/2000/svg';
function sEl(tag, attrs) {
  var n = document.createElementNS(SVGNS, tag);
  for (var k in attrs) if (attrs.hasOwnProperty(k)) n.setAttribute(k, attrs[k]);
  return n;
}
function chartFrame(host, w, h) {
  host.innerHTML = '';
  var svg = sEl('svg', { viewBox: '0 0 ' + w + ' ' + h, role: 'img' });
  host.appendChild(svg);
  return svg;
}
function niceTicks(min, max, count) {
  if (min === max) { min -= 1; max += 1; }
  var span = max - min, step = Math.pow(10, Math.floor(Math.log10(span / count)));
  var err = span / count / step;
  if (err >= 7.5) step *= 10; else if (err >= 3.5) step *= 5; else if (err >= 1.5) step *= 2;
  var lo = Math.floor(min / step) * step, hi = Math.ceil(max / step) * step, out = [];
  for (var v = lo; v <= hi + step * 0.001; v += step) out.push(Number(v.toFixed(10)));
  return out;
}
function axes(svg, w, h, m, xs, ys, xFmt, yFmt, opts) {
  opts = opts || {};
  var g = sEl('g', {});
  ys.forEach(function (v) {
    var y = m.t + (h - m.t - m.b) * (1 - (v - ys[0]) / (ys[ys.length - 1] - ys[0] || 1));
    g.appendChild(sEl('line', { x1: m.l, x2: w - m.r, y1: y, y2: y, class: 'gridline' }));
    var tx = sEl('text', { x: m.l - 6, y: y + 3.5, 'text-anchor': 'end' });
    tx.textContent = yFmt ? yFmt(v) : v;
    g.appendChild(tx);
  });
  var step = Math.max(1, Math.ceil(xs.length / (opts.xTickCount || 7)));
  xs.forEach(function (v, i) {
    if (i % step !== 0 && i !== xs.length - 1) return;
    var x = m.l + (w - m.l - m.r) * (xs.length === 1 ? 0.5 : i / (xs.length - 1));
    var tx = sEl('text', { x: x, y: h - m.b + 14, 'text-anchor': 'middle' });
    tx.textContent = xFmt ? xFmt(v) : v;
    g.appendChild(tx);
  });
  g.appendChild(sEl('line', { x1: m.l, x2: w - m.r, y1: h - m.b, y2: h - m.b, class: 'axis' }));
  svg.appendChild(g);
}
function lineChart(host, o) {
  var w = 720, h = o.height || 260, m = { t: 12, r: 14, b: 30, l: 46 };
  var all = [];
  o.series.forEach(function (s) { s.y.forEach(function (v) { if (v !== null && v !== undefined && !isNaN(v)) all.push(v); }); });
  var ys = niceTicks(Math.min.apply(null, all), Math.max.apply(null, all), 4);
  var svg = chartFrame(host, w, h);
  axes(svg, w, h, m, o.x, ys, o.xFmt, o.yFmt, o);
  var lo = ys[0], hi = ys[ys.length - 1];
  o.series.forEach(function (s) {
    var pts = [];
    s.y.forEach(function (v, i) {
      if (v === null || v === undefined || isNaN(v)) return;
      var x = m.l + (w - m.l - m.r) * (o.x.length === 1 ? 0.5 : i / (o.x.length - 1));
      var y = m.t + (h - m.t - m.b) * (1 - (v - lo) / (hi - lo || 1));
      pts.push([x, y, v, i]);
    });
    if (!pts.length) return;
    svg.appendChild(sEl('polyline', {
      points: pts.map(function (p) { return p[0].toFixed(1) + ',' + p[1].toFixed(1); }).join(' '),
      fill: 'none', stroke: s.color, 'stroke-width': s.width || 1.8, 'stroke-linejoin': 'round'
    }));
    if (o.dots !== false) {
      pts.forEach(function (p) {
        var c = sEl('circle', { cx: p[0].toFixed(1), cy: p[1].toFixed(1), r: 1.9, fill: s.color });
        var ti = sEl('title', {});
        ti.textContent = (o.xFmt ? o.xFmt(o.x[p[3]]) : o.x[p[3]]) + ' · ' + (o.yFmt ? o.yFmt(p[2]) : p[2]) + (s.label ? ' · ' + s.label : '');
        c.appendChild(ti);
        svg.appendChild(c);
      });
    }
  });
  if (o.series.length > 1) host.appendChild(legend(o.series));
}
function legend(series) {
  var d = el('div', 'legend');
  d.innerHTML = series.map(function (s) {
    return '<span><i style="background:' + s.color + '"></i>' + esc(s.label || '') + '</span>';
  }).join('');
  return d;
}
function barChart(host, o) {
  var w = 720, h = o.height || 250, m = { t: 14, r: 12, b: o.rotate ? 74 : 34, l: 46 };
  var vals = o.values.filter(function (v) { return v !== null && !isNaN(v); });
  var ys = niceTicks(Math.min(0, Math.min.apply(null, vals)), Math.max.apply(null, vals), 4);
  var svg = chartFrame(host, w, h);
  axes(svg, w, h, m, o.labels, ys, function () { return ''; }, o.yFmt, { xTickCount: 99 });
  var lo = ys[0], hi = ys[ys.length - 1];
  var band = (w - m.l - m.r) / o.labels.length;
  o.labels.forEach(function (lab, i) {
    var v = o.values[i];
    if (v === null || isNaN(v)) return;
    var y0 = m.t + (h - m.t - m.b) * (1 - (0 - lo) / (hi - lo || 1));
    var y1 = m.t + (h - m.t - m.b) * (1 - (v - lo) / (hi - lo || 1));
    var bw = band * 0.68, x = m.l + band * i + (band - bw) / 2;
    var r = sEl('rect', { x: x, y: Math.min(y0, y1), width: bw, height: Math.max(1.5, Math.abs(y1 - y0)), fill: o.color || '#1f6f8b', rx: 2 });
    var ti = sEl('title', {}); ti.textContent = lab + ' · ' + (o.yFmt ? o.yFmt(v) : v); r.appendChild(ti);
    svg.appendChild(r);
    if (o.rotate) {
      var tx = sEl('text', { x: m.l + band * i + band / 2, y: h - m.b + 10, 'text-anchor': 'end', transform: 'rotate(-38 ' + (m.l + band * i + band / 2) + ' ' + (h - m.b + 10) + ')' });
      tx.textContent = lab.length > 26 ? lab.slice(0, 25) + '…' : lab;
      svg.appendChild(tx);
    } else {
      var tx2 = sEl('text', { x: m.l + band * i + band / 2, y: h - m.b + 14, 'text-anchor': 'middle' });
      tx2.textContent = lab;
      svg.appendChild(tx2);
    }
    if (o.showValues) {
      var vt = sEl('text', { x: m.l + band * i + band / 2, y: (v >= 0 ? y1 - 4 : y1 + 11), 'text-anchor': 'middle', class: 'lbl' });
      vt.textContent = o.yFmt ? o.yFmt(v) : v;
      svg.appendChild(vt);
    }
  });
}
function groupedBars(host, o) {
  var w = 720, h = o.height || 260, m = { t: 14, r: 12, b: o.rotate ? 76 : 36, l: 50 };
  var all = [];
  o.series.forEach(function (s) { s.values.forEach(function (v) { if (v !== null && !isNaN(v)) all.push(v); }); });
  var ys = niceTicks(Math.min(0, Math.min.apply(null, all)), Math.max.apply(null, all), 4);
  var svg = chartFrame(host, w, h);
  axes(svg, w, h, m, o.labels, ys, function () { return ''; }, o.yFmt, { xTickCount: 99 });
  var lo = ys[0], hi = ys[ys.length - 1];
  var band = (w - m.l - m.r) / o.labels.length;
  var nb = o.series.length, bw = band * 0.78 / nb;
  o.labels.forEach(function (lab, i) {
    o.series.forEach(function (s, j) {
      var v = s.values[i];
      if (v === null || isNaN(v)) return;
      var y0 = m.t + (h - m.t - m.b) * (1 - (0 - lo) / (hi - lo || 1));
      var y1 = m.t + (h - m.t - m.b) * (1 - (v - lo) / (hi - lo || 1));
      var x = m.l + band * i + band * 0.11 + bw * j;
      var r = sEl('rect', { x: x, y: Math.min(y0, y1), width: bw * 0.92, height: Math.max(1.5, Math.abs(y1 - y0)), fill: s.color, rx: 2 });
      var ti = sEl('title', {}); ti.textContent = lab + ' · ' + (s.label || '') + ' · ' + (o.yFmt ? o.yFmt(v) : v);
      r.appendChild(ti); svg.appendChild(r);
    });
    var tx = sEl('text', { x: m.l + band * i + band / 2, y: h - m.b + 14, 'text-anchor': o.rotate ? 'end' : 'middle' });
    if (o.rotate) tx.setAttribute('transform', 'rotate(-38 ' + (m.l + band * i + band / 2) + ' ' + (h - m.b + 14) + ')');
    tx.textContent = (o.rotate && lab.length > 24) ? lab.slice(0, 23) + '…' : lab;
    svg.appendChild(tx);
  });
  host.appendChild(legend(o.series));
}
