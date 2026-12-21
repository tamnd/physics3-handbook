/* M2, chapter 12, fig:itf-phasor-polygon. N arrows of length A1 head to tail, each turned by the phase step phi from
   the one before; the red arrow is their sum, of length A1 |sin(N phi/2)/sin(phi/2)|. The chain is turned so that
   the sum points to the right, as in panel (b) of the still picture, figs/M2/m2-12-phasor-polygon.py. Below it, the
   length of the sum against phi for N = 3, 5 and 8 in grey, with the live N in red and its dot at the live phi; the
   live curve replaces its grey twin. The names stand in the right margin at the end of each curve, 12 px apart. */
phbFigure("itf-phasor-polygon", (function () {
  var REFS = [3, 5, 8];
  var W = 340, H = 312, CY = 64, X0 = 30, XS = 240 / 360, Y0 = 290, YS = 12;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function sum(n, phi) {
    var h = phi * Math.PI / 360, s = Math.abs(Math.sin(h)) < 1e-12 ? n : Math.abs(Math.sin(n * h) / Math.sin(h));
    return s < 1e-9 ? 0 : s;
  }
  function X(p) { return X0 + XS * p; }
  function Y(s) { return Y0 - YS * s; }
  function curve(c, n) {
    var pts = [];
    for (var k = 0; k <= 720; k++) pts.push(f(X(k / 2)) + "," + f(Y(sum(n, k / 2))));
    return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>';
  }
  // an arrow from (x1, y1) to (x2, y2) with a head of length hl; c is the class of the shaft, ch of the head
  function arrow(c, ch, x1, y1, x2, y2, hl) {
    var dx = x2 - x1, dy = y2 - y1, L = Math.sqrt(dx * dx + dy * dy), ux = dx / L, uy = dy / L, w = hl * 0.45;
    var bx = x2 - hl * ux, by = y2 - hl * uy;
    return ln(c, x1, y1, bx + 0.3 * hl * ux, by + 0.3 * hl * uy) + '<polygon class="' + ch + '" points="' +
      f(x2) + "," + f(y2) + " " + f(bx - w * uy) + "," + f(by + w * ux) + " " + f(bx + w * uy) + "," + f(by - w * ux) + '"/>';
  }
  function spread(items, hi) {
    items.sort(function (a, b) { return a.y - b.y; });
    var i;
    for (i = 1; i < items.length; i++) items[i].y = Math.max(items[i].y, items[i - 1].y + 12);
    if (items.length && items[items.length - 1].y > hi) {
      items[items.length - 1].y = hi;
      for (i = items.length - 2; i >= 0; i--) items[i].y = Math.min(items[i].y, items[i + 1].y - 12);
    }
    return items;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = sum(v.n, v.phi), m = { n: v.n, s: s, rel: Math.pow(s / v.n, 2), z: 360 / v.n };
      m.say = Math.abs(s - v.n) < 1e-9 ? "line" : s === 0 ? "closed" : "bend";
      return m;
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, j;
      // the chain: points in the plane of the arrows, the first turned by -(N - 1) phi / 2
      var u = Math.min(70, 290 / v.n), p = v.phi * Math.PI / 180, a0 = -(v.n - 1) * p / 2, px = [0], py = [0];
      for (j = 0; j < v.n; j++) {
        px.push(px[j] + u * Math.cos(a0 + j * p));
        py.push(py[j] - u * Math.sin(a0 + j * p));
      }
      var x1 = Math.min.apply(null, px), x2 = Math.max.apply(null, px), y1 = Math.min.apply(null, py), y2 = Math.max.apply(null, py);
      var ox = W / 2 - (x1 + x2) / 2, oy = CY - (y1 + y2) / 2, hl = Math.min(7, 0.3 * u);
      for (j = 0; j < v.n; j++) out.push(arrow("line", "fill-ink", ox + px[j], oy + py[j], ox + px[j + 1], oy + py[j + 1], hl));
      out.push('<circle class="dot" cx="' + f(ox) + '" cy="' + f(oy) + '" r="2.4"/>');
      // a straight chain would hide the sum: then the sum is drawn 9 px under it
      var sy = y2 - y1 < 4 ? 9 : 0;
      if (m.s * u > 10) out.push(arrow("force", "fill-a", ox, oy + sy, ox + px[v.n], oy + py[v.n] + sy, 8));
      else out.push('<circle class="dot-a" cx="' + f(ox + px[v.n]) + '" cy="' + f(oy + py[v.n]) + '" r="3.4"/>');
      // the length of the sum against phi
      for (k = 0; k <= 360; k += 90) out.push(ln("grid", X(k), Y(0), X(k), Y(10)), tx("num", X(k), Y0 + 13, t.num(k, 0)));
      for (k = 2; k <= 10; k += 2) out.push(ln("grid", X(0), Y(k), X(360), Y(k)));
      for (k = 0; k <= 10; k += 2) out.push(tx("num", X0 - 7, Y(k) + 3.5, t.num(k, 0), "end"));
      out.push(ln("axis", X(0), Y(0), X(360), Y(0)), ln("axis", X(0), Y(0), X(0), Y(10.4)));
      out.push(tx("lab", X0 + 4, Y(10) - 9, (t.lang === "vi" ? "tổng" : "sum") + ' / <tspan class="it">A</tspan>' +
        '<tspan class="sub" dy="3">1</tspan>', "start"));
      out.push(tx("lab", W - 2, Y0 + 13, '<tspan class="it">φ</tspan> (°)', "end"));
      var refs = REFS.filter(function (n) { return n !== v.n; });
      refs.forEach(function (n) { out.push(curve("muted", n)); });
      out.push(curve("path", v.n));
      out.push('<circle class="dot-a" cx="' + f(X(v.phi)) + '" cy="' + f(Y(m.s)) + '" r="3.4"/>');
      var items = refs.map(function (n) { return { n: n, y: Y(n), a: false }; });
      items.push({ n: v.n, y: Y(v.n), a: true });
      spread(items, Y0 - 4).forEach(function (it) {
        out.push(tx(it.a ? "num a" : "num", X(360) + 8, it.y + 3.5, '<tspan class="it">N</tspan> = ' + it.n, "start"));
      });
      return out.join("");
    },
  };
})());
