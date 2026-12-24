/* F4, chapter 9, fig:lgd-harmonic. The real spherical harmonic S_l^m(cos theta) cos(m phi) of eq:lgd-general, with
   S_l^m the Schmidt function of eq:lgd-schmidt. The reader sets l from 0 to 6 and m from 0 to 6; an m above l is taken
   as l. (a) The sphere in the orthographic view from latitude 20 degrees and east longitude 15 degrees, as in
   figs/F4/_f4_09.py harmonic(): the patches where the pattern is positive in accent, the negative ones grey, and the
   nodal lines thin (class axis), l - m circles of latitude (the zeros of S_l^m) and m great circles through the poles
   (the zeros of cos m phi). For m = 1 the view is from east longitude 45 degrees, so that the meridian at 90 degrees
   is not on the rim. Each patch is a rectangle in theta and phi, cut into pieces no wider than 30 degrees and clipped
   to the near half of the sphere as in harmonic(): where an edge passes behind, the outline follows the rim by the
   shorter arc. All the pieces of one sign go in one path, so no seam shows. (b) S_l^m against theta from 0 to 180
   degrees, with dots at its zeros. The readout counts the two kinds of nodal lines. At the start, l = 3 and m = 2: the
   still picture figs/F4/f4-09-harmonic.py. */
phbFigure("lgd-harmonics", (function () {
  var W = 400, H = 240;
  var CX = 100, CY = 122, RS = 84;                           // (a) the sphere
  var BX0 = 232, BX1 = 388, BT = 40, BB = 200;               // (b) theta from 0 to 180, S from -1 to 1
  var EL = 20 * Math.PI / 180, ST = 3 * Math.PI / 180, CUT = 30 * Math.PI / 180;
  var D, U, V;
  function look(m) {                                         // the view: toward the reader D, screen axes U, V
    var az = (m === 1 ? 45 : 15) * Math.PI / 180;
    D = [Math.cos(EL) * Math.cos(az), Math.cos(EL) * Math.sin(az), Math.sin(EL)];
    U = [-Math.sin(az), Math.cos(az), 0];
    V = [D[1] * U[2] - D[2] * U[1], D[2] * U[0] - D[0] * U[2], D[0] * U[1] - D[1] * U[0]];
  }

  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function minus(s) { return s.charAt(0) === "-" ? "−" + s.slice(1) : s; }
  function whole(v, k, a, b, d) {
    var x = Math.round(Number(v[k]));
    return isNaN(x) ? d : Math.max(a, Math.min(b, x));
  }
  function degree(v) { var l = whole(v, "l", 0, 6, 3); return { l: l, m: Math.min(whole(v, "m", 0, 6, 2), l) }; }
  function fact(n) { var p = 1, k; for (k = 2; k <= n; k++) { p *= k; } return p; }
  // the Schmidt function S_l^m(cos th), without the phase (-1)^m, as eq:lgd-assoc and eq:lgd-schmidt
  function schmidt(l, m, th) {
    var x = Math.cos(th), s = Math.sin(th), pmm = 1, k, p0, p1, p2;
    for (k = 1; k <= m; k++) { pmm *= (2 * k - 1) * s; }
    if (l === m) { p2 = pmm; }
    else {
      p0 = pmm; p1 = x * (2 * m + 1) * pmm; p2 = p1;
      for (k = m + 2; k <= l; k++) { p2 = ((2 * k - 1) * x * p1 - (k + m - 1) * p0) / (k - m); p0 = p1; p1 = p2; }
    }
    return m === 0 ? p2 : p2 * Math.sqrt(2 * fact(l - m) / fact(l + m));
  }
  function zeros(l, m) {
    var out = [], n = 1800, k, a, b, fa, fb, c, fc, j;
    for (k = 1; k < n - 1; k++) {
      a = Math.PI * k / n; b = Math.PI * (k + 1) / n;
      fa = schmidt(l, m, a); fb = schmidt(l, m, b);
      if (fa * fb < 0) {
        for (j = 0; j < 50; j++) {
          c = 0.5 * (a + b); fc = schmidt(l, m, c);
          if ((fc < 0) === (fa < 0)) { a = c; fa = fc; } else { b = c; }
        }
        out.push(0.5 * (a + b));
      }
    }
    return out;
  }
  function xyz(th, ph) { return [Math.sin(th) * Math.cos(ph), Math.sin(th) * Math.sin(ph), Math.cos(th)]; }
  function dot(p, q) { return p[0] * q[0] + p[1] * q[1] + p[2] * q[2]; }
  function flat(p) { return f(CX + RS * dot(p, U)) + "," + f(CY - RS * dot(p, V)); }
  function rim(e1, e2) {                                      // the rim from e1 to e2 by the shorter arc
    var a1 = Math.atan2(dot(e1, V), dot(e1, U)), a2 = Math.atan2(dot(e2, V), dot(e2, U)), out = [], k, n, a;
    var turn = ((a2 - a1 + Math.PI) % (2 * Math.PI) + 2 * Math.PI) % (2 * Math.PI) - Math.PI;
    n = Math.max(Math.ceil(Math.abs(turn) / ST), 1);
    for (k = 1; k < n; k++) {
      a = a1 + turn * k / n;
      out.push(f(CX + RS * Math.cos(a)) + "," + f(CY - RS * Math.sin(a)));
    }
    return out;
  }
  function cuts(a, b) {
    var n = Math.max(Math.ceil((b - a) / CUT - 1e-9), 1), out = [], k;
    for (k = 0; k < n; k++) { out.push([a + (b - a) * k / n, a + (b - a) * (k + 1) / n]); }
    return out;
  }
  function seq(a, b) {
    var n = Math.max(Math.ceil(Math.abs(b - a) / ST), 1), out = [], k;
    for (k = 0; k <= n; k++) { out.push(a + (b - a) * k / n); }
    return out;
  }
  function piece(t0, t1, p0, p1) {                           // the outline of one piece, clipped to the near side
    var ring = [], pts, side, k0 = 0, k, n, a, b, sa, sb, c, w, ex = null, poly = [];
    seq(p0, p1).forEach(function (p) { ring.push([t0, p]); });
    seq(t0, t1).slice(1).forEach(function (t) { ring.push([t, p1]); });
    seq(p1, p0).slice(1).forEach(function (p) { ring.push([t1, p]); });
    seq(t1, t0).slice(1).forEach(function (t) { ring.push([t, p0]); });
    pts = ring.map(function (q) { return xyz(q[0], q[1]); });
    side = pts.map(function (p) { return dot(p, D); });
    for (k = 1; k < side.length; k++) { if (side[k] > side[k0]) { k0 = k; } }
    if (side[k0] <= 0) { return null; }
    pts = pts.slice(k0).concat(pts.slice(0, k0)); side = side.slice(k0).concat(side.slice(0, k0));
    n = pts.length;
    for (k = 1; k <= n; k++) {
      a = pts[k - 1]; b = pts[k % n]; sa = side[k - 1]; sb = side[k % n];
      if ((sa > 0) !== (sb > 0)) {
        w = sa / (sa - sb);
        c = [a[0] + (b[0] - a[0]) * w, a[1] + (b[1] - a[1]) * w, a[2] + (b[2] - a[2]) * w];
        w = dot(c, D); c = [c[0] - w * D[0], c[1] - w * D[1], c[2] - w * D[2]];
        w = Math.sqrt(dot(c, c)); c = [c[0] / w, c[1] / w, c[2] / w];
        if (sa > 0) { ex = c; } else { poly = poly.concat(rim(ex, c)); }
        poly.push(flat(c));
      }
      if (sb > 0) { poly.push(flat(b)); }
    }
    return "M" + poly.join(" L") + " Z";
  }
  function sphere(l, m, ths) {
    var out = [], phs = [], pos = [], neg = [], i, j, k, t0, t1, p0, p1, sign;
    look(m);
    if (m === 0) { phs = [0, 2 * Math.PI]; }
    else { for (k = 0; k <= 2 * m; k++) { phs.push((k + 0.5) * Math.PI / m); } }
    for (i = 0; i < ths.length - 1; i++) {
      t0 = ths[i]; t1 = ths[i + 1];
      for (j = 0; j < phs.length - 1; j++) {
        p0 = phs[j]; p1 = phs[j + 1];
        sign = schmidt(l, m, 0.5 * (t0 + t1)) * Math.cos(m * 0.5 * (p0 + p1));
        cuts(t0, t1).forEach(function (tt) {
          cuts(p0, p1).forEach(function (pp) {
            var d = piece(tt[0], tt[1], pp[0], pp[1]);
            if (d) { (sign > 0 ? pos : neg).push(d); }
          });
        });
      }
    }
    if (pos.length) { out.push('<path class="fill-a" fill-opacity="0.55" d="' + pos.join(" ") + '"/>'); }
    if (neg.length) { out.push('<path class="fill-ink" fill-opacity="0.3" d="' + neg.join(" ") + '"/>'); }
    function thin(run) {
      if (run.length > 1) { out.push('<polyline class="axis" points="' + run.join(" ") + '"/>'); }
    }
    function visible(curve) {
      var run = [];
      curve.forEach(function (p) {
        if (dot(p, D) > 0) { run.push(flat(p)); } else { thin(run); run = []; }
      });
      thin(run);
    }
    ths.slice(1, -1).forEach(function (t) {
      var c = [], k;
      for (k = 0; k <= 360; k++) { c.push(xyz(t, 2 * Math.PI * k / 360)); }
      visible(c);
    });
    if (m > 0) {
      phs.slice(0, -1).forEach(function (p) {
        var c = [], k;
        for (k = 0; k <= 180; k++) { c.push(xyz(Math.PI * k / 180, p)); }
        visible(c);
      });
    }
    out.push('<circle class="line" cx="' + f(CX) + '" cy="' + f(CY) + '" r="' + f(RS) + '"/>');
    return out.join("");
  }
  function QX(t) { return BX0 + (BX1 - BX0) * t / Math.PI; }
  function QY(y) { return BB - (BB - BT) * (y + 1) / 2; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var d = degree(v), say;
      if (Number(v.m) > d.l) { say = "cut"; }
      else if (d.m === 0) { say = "zonal"; }
      else if (d.m === d.l) { say = "sectoral"; }
      else { say = "tesseral"; }
      return { circles: zeros(d.l, d.m).length, meridians: d.m, say: say };
    },
    draw: function (v, m, tr) {
      var d = degree(v), zs = zeros(d.l, d.m), pts = [], k, t;
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push(sphere(d.l, d.m, [0].concat(zs, [Math.PI])));
      out.push(tx("lab", CX, 16, it("ℓ") + " = " + d.l + ", " + it("m") + " = " + d.m));
      out.push(ln("axis", BX0, BB, BX1 + 6, BB), ln("axis", BX0, BB, BX0, BT - 6));
      out.push(ln("grid", BX0, QY(0), BX1, QY(0)));
      [0, 90, 180].forEach(function (x) {
        out.push(ln("tick", QX(x * Math.PI / 180), BB, QX(x * Math.PI / 180), BB - 4),
          tx("num", QX(x * Math.PI / 180), BB + 13, String(x)));
      });
      [-1, 0, 1].forEach(function (y) {
        out.push(ln("tick", BX0, QY(y), BX0 + 4, QY(y)), tx("num", BX0 - 4, QY(y) + 3.5, minus(String(y)), "end"));
      });
      for (k = 0; k <= 360; k++) { t = Math.PI * k / 360; pts.push(f(QX(t)) + "," + f(QY(schmidt(d.l, d.m, t)))); }
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      zs.forEach(function (z) {
        out.push('<circle class="dot" cx="' + f(QX(z)) + '" cy="' + f(QY(0)) + '" r="2.2"/>');
      });
      out.push(tx("num", BX1 + 6, BB + 27, it("θ") + " (°)", "end"));
      out.push(tx("num", BX0 + 6, BT - 10, it("S") + '<tspan class="sub" dy="3">' + it("ℓ") + '</tspan>' +
        '<tspan class="sup" dy="-8">' + it("m") + "</tspan>", "start"));
      out.push(tx("lab", 8, 14, "(a)", "start"), tx("lab", BX0 - 36, 14, "(b)", "start"));
      return out.join("");
    },
  };
})());
