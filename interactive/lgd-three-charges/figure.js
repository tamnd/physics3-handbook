/* F4, chapter 9, fig:lgd-three-charges. The linear quadrupole of ex:lgd-three-charges, q = 1 nC at z = d and -d and
   -2q at the origin, d = 1 cm, k = 8.9875517874e9 N m^2/C^2, on a circle of radius r round the charges. The reader
   sets r from 1.2 to 10 cm and the last term L = 2, 4, ..., 10 of the series, which for r > d has only even terms,
   V = 2 k q sum d^l/r^(l+1) P_l(cos theta). Against theta from 0 to 180 degrees: (a) the exact sum of the three
   point potentials (accent), the quadrupole term (dashed) and the sum up to L (dots every 6 degrees); (b) the
   errors of the two sums in percent of the exact value on the axis, on a scale that grows with the largest error.
   The scales of V and of the errors are 1, 2 or 5 times a power of ten. The readout gives the exact value and the
   sum up to L on the axis and the largest error of that sum. At the start, r = 5 cm and L = 4: the still picture
   figs/F4/f4-09-three-charges.py, with 14.979 V and 14.955 V on the axis. */
phbFigure("lgd-three-charges", (function () {
  var W = 400, H = 240;
  var AX0 = 46, AX1 = 180, AT = 30, AB = 200;                  // (a) theta from 0 to 180, V on a nice scale
  var BX0 = 236, BX1 = 388, BT = 30, BB = 200;                 // (b) theta from 0 to 180, error in percent
  var K = 8.9875517874e9, Q = 1e-9, D = 0.01;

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
  function clamp(x, a, b) { return Math.max(a, Math.min(b, x)); }
  function get(v, k, a, b, d) { var x = Number(v[k]); return clamp(isNaN(x) ? d : x, a, b); }
  function legendre(n, x) {
    var p0 = 1, p1 = x, p2, k;
    if (n === 0) { return 1; }
    for (k = 1; k < n; k++) { p2 = ((2 * k + 1) * x * p1 - k * p0) / (k + 1); p0 = p1; p1 = p2; }
    return p1;
  }
  function exact(r, th) {
    var c = Math.cos(th * Math.PI / 180), z = r * c, s = r * Math.sqrt(Math.max(0, 1 - c * c));
    return K * Q * (1 / Math.hypot(s, z - D) - 2 / r + 1 / Math.hypot(s, z + D));
  }
  function series(r, th, L) {
    var c = Math.cos(th * Math.PI / 180), v = 0, l;
    for (l = 2; l <= L; l += 2) { v += 2 * K * Q * Math.pow(D, l) / Math.pow(r, l + 1) * legendre(l, c); }
    return v;
  }
  function nice(x) {                                           // the smallest 1, 2 or 5 times 10^k at or above x
    var p = Math.pow(10, Math.floor(Math.log10(x))), m = x / p;
    return (m <= 1 ? 1 : m <= 2 ? 2 : m <= 5 ? 5 : 10) * p;
  }
  function digits(step) { return Math.max(0, -Math.floor(Math.log10(step) + 1e-9)); }
  function inputs(v) {
    var L = Math.round(get(v, "L", 2, 10, 4) / 2) * 2;
    return { r: get(v, "r", 1.2, 10, 5) / 100, L: L };
  }
  function curves(r, L) {
    var k, th, e, top = exact(r, 0), o = { th: [], ex: [], v2: [], vl: [], e2: [], el: [], worst: 0 };
    for (k = 0; k <= 180; k++) {
      th = k; e = exact(r, th);
      o.th.push(th); o.ex.push(e); o.v2.push(series(r, th, 2)); o.vl.push(series(r, th, L));
      o.e2.push(100 * (o.v2[k] - e) / top); o.el.push(100 * (o.vl[k] - e) / top);
      o.worst = Math.max(o.worst, Math.abs(o.el[k]));
    }
    return o;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = inputs(v), o = curves(p.r, p.L), say;
      if (o.worst < 0.5) { say = "close"; }
      else if (o.worst < 5) { say = "fair"; }
      else { say = "poor"; }
      return { exact: o.ex[0], sum: o.vl[0], worst: o.worst, say: say };
    },
    draw: function (v, m, tr) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var p = inputs(v), o = curves(p.r, p.L), top = o.ex[0], sv = nice(top / 2), vmax = 2.2 * sv, vmin = -1.1 * sv;
      var em = 0, k, se, pts;
      for (k = 0; k <= 180; k++) { em = Math.max(em, Math.abs(o.e2[k]), Math.abs(o.el[k])); }
      se = nice(Math.max(em, 0.1));
      function PX(t) { return AX0 + (AX1 - AX0) * t / 180; }
      function PY(y) { return AB - (AB - AT) * (clamp(y, vmin, vmax) - vmin) / (vmax - vmin); }
      function QX(t) { return BX0 + (BX1 - BX0) * t / 180; }
      function QY(y) { return BB - (BB - BT) * (clamp(y, -1.1 * se, 1.1 * se) + 1.1 * se) / (2.2 * se); }
      function poly(c, X, Y, xs, ys) {
        var q = [], j;
        for (j = 0; j < xs.length; j++) { q.push(f(X(xs[j])) + "," + f(Y(ys[j]))); }
        return '<polyline class="' + c + '" points="' + q.join(" ") + '"/>';
      }
      // (a) the potential
      out.push(ln("axis", AX0, AB, AX1 + 6, AB), ln("axis", AX0, AB, AX0, AT - 6), ln("grid", AX0, PY(0), AX1, PY(0)));
      [0, 90, 180].forEach(function (x) {
        out.push(ln("tick", PX(x), AB, PX(x), AB - 4), tx("num", PX(x), AB + 13, String(x)));
      });
      [-1, 0, 1, 2].forEach(function (n) {
        out.push(ln("tick", AX0, PY(n * sv), AX0 + 4, PY(n * sv)),
                 tx("num", AX0 - 4, PY(n * sv) + 3.5, minus(tr.num(n * sv, digits(sv))), "end"));
      });
      out.push(poly("alt", PX, PY, o.th, o.v2), poly("path", PX, PY, o.th, o.ex));
      for (k = 0; k <= 180; k += 6) {
        out.push('<circle class="dot" cx="' + f(PX(o.th[k])) + '" cy="' + f(PY(o.vl[k])) + '" r="1.6"/>');
      }
      out.push(tx("num", AX1 + 6, AB + 27, it("θ") + " (°)", "end"));
      out.push(tx("num", AX0 + 6, AT - 10, it("V") + " (V)", "start"));
      // (b) the errors in percent of the exact value on the axis
      out.push(ln("axis", BX0, BB, BX1 + 6, BB), ln("axis", BX0, BB, BX0, BT - 6), ln("grid", BX0, QY(0), BX1, QY(0)));
      [0, 90, 180].forEach(function (x) {
        out.push(ln("tick", QX(x), BB, QX(x), BB - 4), tx("num", QX(x), BB + 13, String(x)));
      });
      [-1, 0, 1].forEach(function (n) {
        out.push(ln("tick", BX0, QY(n * se), BX0 + 4, QY(n * se)),
                 tx("num", BX0 - 4, QY(n * se) + 3.5, minus(tr.num(n * se, digits(se))), "end"));
      });
      out.push(poly("alt", QX, QY, o.th, o.e2), poly("line", QX, QY, o.th, o.el));
      out.push(tx("num", BX1 + 6, BB + 27, it("θ") + " (°)", "end"));
      out.push(tx("num", BX0 + 6, BT - 10, "%", "start"));
      out.push(tx("lab", 8, 14, "(a)", "start"), tx("lab", BX0 - 46, 14, "(b)", "start"));
      out.push(tx("lab a", BX1, BT - 10, it("r") + " = " + tr.num(100 * p.r, 1) + " cm, " + it("ℓ") + " ≤ " + p.L,
                  "end"));
      return out.join("");
    },
  };
})());
