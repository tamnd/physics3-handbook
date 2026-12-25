/* F4, chapter 10, fig:bsl-tail. J_n and its far form eq:bsl-large, F = sqrt(2/(pi x)) cos(x - n pi/2 - pi/4), for
   the order n from 0 to 3, from x = 0 to 30. J_n is Bessel's integral, the mean over tau of cos(n tau - x sin tau) on
   256 equal steps, as in figs/F4/_f4_10.py. J_n is drawn in accent and the form dashed; the form is cut where it
   leaves the frame, from -0.6 to 1.6, near x = 0. The dots at the point x mark J_n(x) (accent) and the form (hollow).
   The readout gives the two values and the form minus J_n; the sentence gives the size of the fraction
   (n^2 - 1/4)/x^2 of the equation for v, small below 0.1. At the start, n = 0 and x = 5, it is the still picture
   figs/F4/f4-10-tail.py, with J_0(5) = -0.1776 and the form -0.1704. */
phbFigure("bsl-tail", (function () {
  var W = 400, H = 222;
  var X0 = 44, X1 = 384, YT = 24, YB = 184, LO = -0.6, HI = 1.6;

  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub it" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  function minus(s) { return s.charAt(0) === "-" ? "−" + s.slice(1) : s; }
  function clamp(x, a, b) { return Math.max(a, Math.min(b, x)); }
  function get(v, k, a, b, d) { var x = Number(v[k]); return clamp(isNaN(x) ? d : x, a, b); }
  var ST = 256, SN = [], CS = [], i;
  for (i = 0; i < ST; i++) { SN.push(Math.sin(2 * Math.PI * i / ST)); }
  function jn(n, x) {
    var s = 0, k;
    for (k = 0; k < ST; k++) { s += Math.cos(n * 2 * Math.PI * k / ST - x * SN[k]); }
    return s / ST;
  }
  function far(n, x) { return Math.sqrt(2 / (Math.PI * x)) * Math.cos(x - n * Math.PI / 2 - Math.PI / 4); }
  function X(x) { return X0 + (X1 - X0) * x / 30; }
  function Y(y) { return YB - (YB - YT) * (y - LO) / (HI - LO); }
  // A curve as polylines cut where it leaves the band LO..HI, each piece ending on the edge of the frame.
  function lines(cls, xs, ys) {
    var out = [], cur = [], k, ia, ib, e;
    function pt(x, y) { return f(X(x)) + "," + f(Y(y)); }
    function at(k, e) { return xs[k - 1] + (xs[k] - xs[k - 1]) * (e - ys[k - 1]) / (ys[k] - ys[k - 1]); }
    function inside(y) { return y >= LO && y <= HI; }
    function flush() {
      if (cur.length > 1) { out.push('<polyline class="' + cls + '" points="' + cur.join(" ") + '"/>'); }
      cur = [];
    }
    for (k = 0; k < xs.length; k++) {
      ib = inside(ys[k]);
      if (k > 0) {
        ia = inside(ys[k - 1]);
        if (ia && !ib) { e = ys[k] > HI ? HI : LO; cur.push(pt(at(k, e), e)); flush(); }
        else if (!ia && ib) { e = ys[k - 1] > HI ? HI : LO; cur.push(pt(at(k, e), e)); }
      }
      if (ib) { cur.push(pt(xs[k], ys[k])); }
    }
    flush();
    return out.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = Math.round(get(v, "n", 0, 3, 0)), x = get(v, "x", 0.5, 30, 5);
      var j = jn(n, x), form = far(n, x), frac = Math.abs(n * n - 0.25) / (x * x);
      return { j: j, form: form, diff: form - j, frac: frac, say: frac < 0.1 ? "small" : "large" };
    },
    draw: function (v, m, tr) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var n = Math.round(get(v, "n", 0, 3, 0)), x = get(v, "x", 0.5, 30, 5), xs = [], js = [], fs = [], k, s;
      out.push(ln("axis", X0, YB, X1 + 6, YB), ln("axis", X0, YB, X0, YT - 6), ln("grid", X0, Y(0), X1, Y(0)));
      [0, 5, 10, 20, 30].forEach(function (t) {
        out.push(ln("tick", X(t), YB, X(t), YB - 4), tx("num", X(t), YB + 13, String(t)));
      });
      [-0.5, 0, 0.5, 1].forEach(function (t) {
        out.push(ln("tick", X0, Y(t), X0 + 4, Y(t)), tx("num", X0 - 4, Y(t) + 3.5, minus(String(t)).replace(".", tr.lang === "vi" ? "," : "."), "end"));
      });
      for (k = 0; k <= 1200; k++) {
        s = 30 * k / 1200; xs.push(s); js.push(jn(n, s)); fs.push(s > 0 ? far(n, s) : 1e9);
      }
      out.push(lines("alt", xs, fs), lines("path", xs, js));
      out.push(ln("ref", X(x), YB, X(x), Y(Math.max(m.j, clamp(m.form, LO, HI)))));
      out.push('<circle class="dot-a" cx="' + f(X(x)) + '" cy="' + f(Y(m.j)) + '" r="3"/>');
      if (m.form >= LO && m.form <= HI) {
        out.push('<circle class="body" cx="' + f(X(x)) + '" cy="' + f(Y(m.form)) + '" r="3.2"/>');
      }
      out.push(tx("num", X1 + 6, YB + 27, it("x"), "end"));
      // the key, in a corner the curves never reach for x above 21
      out.push(ln("path", 292, 30, 312, 30), tx("lab", 318, 34, it("J") + sub("n"), "start"));
      out.push(ln("alt", 292, 46, 312, 46), tx("lab", 318, 50, tr.lang === "vi" ? "dạng xa" : "far form", "start"));
      return out.join("");
    },
  };
})());
