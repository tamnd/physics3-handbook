/* F4, chapter 10, fig:bsl-airy. The Airy pattern of eq:bsl-airy, I/I_0 = (2 J_1(v)/v)^2 with v = pi D sin(theta)/
   lambda, against the angle theta in seconds of arc, for an opening D from 50 to 300 mm and the wavelength lambda
   from 400 to 700 nm. J_1 is Bessel's integral on 256 steps, as in figs/F4/_f4_10.py, exact far beyond the largest v
   here (about 80). (a) The pattern from 0 to 4 arcseconds (accent) and 50 times it (thin, grey), cut at the top of
   the frame; a dot on the axis marks theta_1 = 1.22 lambda/D. Its axis is named "brightness", I/I_0. (b) Two points
   at the angle s apart, centred on the axis from -4 to 4 arcseconds: the two patterns (dashed) and their sum
   (accent), all over the peak of the sum (the axis "brightness over its peak"), with a dashed line at the height of
   the middle. The sentence says whether the points sit within 1 percent of the Rayleigh limit, beyond it, inside it
   with a dip, or so close that the sum has one peak. The readout gives theta_1 in arcseconds and the dip, the sum at
   the middle over its peak; the peak is the largest of 400 samples from the middle to s/2 + theta_1, and the middle
   itself. At the start, D = 100 mm, 550 nm and s = 1.384 arcseconds = theta_1, it draws the curves of the still
   picture figs/F4/f4-10-airy.py against the angle, with the dip 0.735 of the text. */
phbFigure("bsl-airy", (function () {
  var W = 400, H = 214, AS = 180 * 3600 / Math.PI;
  var AX0 = 40, AX1 = 182, BX0 = 236, BX1 = 382, YT = 30, YB = 170, TOP = 1.1;

  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  function minus(s) { return s.charAt(0) === "-" ? "−" + s.slice(1) : s; }
  function clamp(x, a, b) { return Math.max(a, Math.min(b, x)); }
  function get(v, k, a, b, d) { var x = Number(v[k]); return clamp(isNaN(x) ? d : x, a, b); }
  var ST = 256, SN = [], i;
  for (i = 0; i < ST; i++) { SN.push(Math.sin(2 * Math.PI * i / ST)); }
  function j1(x) {
    var s = 0, k;
    for (k = 0; k < ST; k++) { s += Math.cos(2 * Math.PI * k / ST - x * SN[k]); }
    return s / ST;
  }
  function airy(v) { return Math.abs(v) < 1e-9 ? 1 : Math.pow(2 * j1(v) / v, 2); }
  function inputs(v) {
    return { D: get(v, "D", 50, 300, 100), lam: get(v, "lam", 400, 700, 550), s: get(v, "s", 0, 6, 1.384) };
  }
  // The pattern at the angle th (arcseconds) for the opening D (mm) and the wavelength lam (nm).
  function pat(th, p) { return airy(Math.PI * p.D * 1e-3 * Math.sin(th / AS) / (p.lam * 1e-9)); }
  function say(r, dip) {
    if (Math.abs(r - 1) < 0.01) { return "limit"; }
    return r > 1 ? "apart" : (dip < 0.9999 ? "close" : "one");
  }
  function sum(th, p) { return pat(th - p.s / 2, p) + pat(th + p.s / 2, p); }
  // A curve as a polyline cut where it rises above top, each piece ending on the edge.
  function lines(cls, xs, ys, X, Y, top) {
    var out = [], cur = [], k, e;
    function flush() {
      if (cur.length > 1) { out.push('<polyline class="' + cls + '" points="' + cur.join(" ") + '"/>'); }
      cur = [];
    }
    for (k = 0; k < xs.length; k++) {
      if (k > 0 && (ys[k] > top) !== (ys[k - 1] > top)) {
        e = xs[k - 1] + (xs[k] - xs[k - 1]) * (top - ys[k - 1]) / (ys[k] - ys[k - 1]);
        cur.push(f(X(e)) + "," + f(Y(top)));
        if (ys[k] > top) { flush(); }
      }
      if (ys[k] <= top) { cur.push(f(X(xs[k])) + "," + f(Y(ys[k]))); }
    }
    flush();
    return out.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = inputs(v), th1 = 1.22 * p.lam * 1e-9 / (p.D * 1e-3) * AS, mid = sum(0, p), peak = mid, k, t;
      for (k = 1; k <= 400; k++) {
        t = (p.s / 2 + th1) * k / 400;
        peak = Math.max(peak, sum(t, p));
      }
      peak = Math.max(peak, sum(p.s / 2, p));
      var dip = mid / peak;
      return { th1: th1, ratio: p.s / th1, dip: dip, say: say(p.s / th1, dip) };
    },
    draw: function (v, m, tr) {
      var p = inputs(v), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var peak = (m.dip > 0) ? sum(0, p) / m.dip : 1, xs = [], ya = [], y50 = [], y1 = [], y2 = [], ys = [], k, t;
      function XA(x) { return AX0 + (AX1 - AX0) * x / 4; }
      function XB(x) { return BX0 + (BX1 - BX0) * (x + 4) / 8; }
      function Y(y) { return YB - (YB - YT) * y / TOP; }
      [[AX0, AX1, XA, [0, 1, 2, 3, 4]], [BX0, BX1, XB, [-4, -2, 0, 2, 4]]].forEach(function (a) {
        [0.5, 1].forEach(function (g) { out.push(ln("grid", a[0], Y(g), a[1], Y(g))); });
        out.push(ln("axis", a[0], YB, a[1] + 6, YB), ln("axis", a[0], YB, a[0], YT - 8));
        a[3].forEach(function (t) {
          out.push(ln("tick", a[2](t), YB, a[2](t), YB - 4), tx("num", a[2](t), YB + 13, minus(tr.num(t, 0))));
        });
        [0, 0.5, 1].forEach(function (g) {
          out.push(ln("tick", a[0], Y(g), a[0] + 4, Y(g)),
            tx("num", a[0] - 4, Y(g) + 3.5, tr.num(g, g % 1 ? 1 : 0), "end"));
        });
        out.push(tx("num", a[1] + 6, YB + 27, it("θ") + " (″)", "end"));
      });
      for (k = 0; k <= 600; k++) {
        t = 4 * k / 600; xs.push(t); ya.push(pat(t, p)); y50.push(50 * pat(t, p));
      }
      out.push(lines("muted", xs, y50, XA, Y, TOP), lines("path", xs, ya, XA, Y, TOP));
      out.push('<circle class="dot-a" cx="' + f(XA(Math.min(m.th1, 4))) + '" cy="' + f(YB) + '" r="2.6"/>');
      out.push(tx("num", AX0 + 6, YT - 12, tr.lang === "vi" ? "độ sáng" : "brightness", "start"));
      out.push(tx("lab", AX1 - 2, YT + 6, "×50", "end"));
      xs = [];
      for (k = 0; k <= 600; k++) {
        t = -4 + 8 * k / 600; xs.push(t);
        y1.push(pat(t + p.s / 2, p) / peak); y2.push(pat(t - p.s / 2, p) / peak); ys.push(sum(t, p) / peak);
      }
      out.push(lines("alt", xs, y1, XB, Y, TOP), lines("alt", xs, y2, XB, Y, TOP), lines("path", xs, ys, XB, Y, TOP));
      out.push(ln("ref", BX0, Y(m.dip), BX1, Y(m.dip)));
      out.push('<circle class="dot-a" cx="' + f(XB(0)) + '" cy="' + f(Y(m.dip)) + '" r="2.6"/>');
      out.push(tx("num", BX0 + 6, YT - 12, tr.lang === "vi" ? "độ sáng so với đỉnh" : "brightness over its peak",
        "start"));
      out.push(tx("lab", (AX0 + AX1) / 2, H - 4, tr.lang === "vi" ? "(a) hình nhiễu xạ" : "(a) the pattern"));
      out.push(tx("lab", (BX0 + BX1) / 2, H - 4, tr.lang === "vi" ? "(b) hai điểm" : "(b) two points"));
      return out.join("");
    },
  };
})());
