/* T1, chapter 10, fig:fre-lab-curves. An alkaline AA cell runs flat through a load R. With s = q/2.65 Ah its voltage at
   rest is E = 1.52 - 0.36 s + 0.08 exp(-s/0.04) + 0.047 ln(1 - s) and its inner resistance r = 0.24 + 2.2 s^2, the model
   of figs/T1/_t1_10_cell.py. The load gets the area under V = E R/(R + r), the cell keeps the strip up to E as heat. */
phbFigure("fre-cell", (function () {
  var Q0 = 2.65, END = 0.8, W = 380, H = 226, X0 = 46, X1 = 356, Y0 = 186, Y1 = 26;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sx(q) { return X0 + (X1 - X0) * q / 2.8; }
  function sy(u) { return Y0 - (Y0 - Y1) * u / 1.8; }
  function path(c, pts, end) {
    return '<path class="' + c + '" d="' + pts.map(function (p, i) {
      return (i ? "L" : "M") + f(sx(p[0])) + " " + f(sy(p[1]));
    }).join("") + (end || "") + '"/>';
  }
  function rest(s) { return 1.52 - 0.36 * s + 0.08 * Math.exp(-s / 0.04) + 0.047 * Math.log(1 - s); }
  function inner(s) { return 0.24 + 2.2 * s * s; }
  function volt(R, s) { return rest(s) * R / (R + inner(s)); }
  // the share of the charge at which the voltage under load has come down to 0.80 V
  function flat(R) {
    var a = 0, b = 0.9999, i, m;
    for (i = 0; i < 60; i++) { m = (a + b) / 2; if (volt(R, m) > END) a = m; else b = m; }
    return a;
  }
  // Simpson's rule from 0 to s
  function sum(g, s) {
    var n = 200, h = s / n, t = g(0) + g(s), i;
    for (i = 1; i < n; i++) t += (i % 2 ? 4 : 2) * g(i * h);
    return t * h / 3;
  }
  function curve(g, a, b) {
    var pts = [], i;
    for (i = 0; i <= 80; i++) pts.push([Q0 * (a + (b - a) * i / 80), g(a + (b - a) * i / 80)]);
    return pts;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var R = v.R, end = flat(R), s = Math.min(v.q / Q0, end), all = 3.6 * Q0 * sum(rest, s);
      var work = 3.6 * Q0 * sum(function (x) { return volt(R, x); }, s);
      var time = Q0 * sum(function (x) { return (R + inner(x)) / rest(x); }, s);
      return { V: volt(R, s), t: time, work: work, lost: all - work, share: s > 0 ? 100 * work / all : 100 * R / (R + 0.24),
        q: s * Q0, end: end * Q0, say: s === 0 ? "start" : s < end ? "run" : R < 5 ? "fast" : "flat" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var s = m.q / Q0, end = m.end / Q0, load = function (x) { return volt(v.R, x); };
      var low = curve(load, 0, s), up = curve(rest, 0, s).reverse();
      if (s > 0) out.push(path("fill-soft", low, "L" + f(sx(m.q)) + " " + f(Y0) + "L" + f(X0) + " " + f(Y0) + "Z"));
      [0.4, 0.8, 1.2, 1.6].forEach(function (u) {
        out.push(ln("grid", X0, sy(u), X1, sy(u)), tx("num", X0 - 6, sy(u) + 3.5, t.num(u, 1), "end"));
      });
      if (s > 0) out.push(path("fill-a", low.concat(up), "Z"));
      [0, 0.5, 1, 1.5, 2, 2.5].forEach(function (q) {
        out.push(ln("tick", sx(q), Y0, sx(q), Y0 + 4), tx("num", sx(q), Y0 + 15, t.num(q, 1)));
      });
      out.push(ln("axis", X0, Y0, X1 + 8, Y0), ln("axis", X0, Y0, X0, Y1 - 8));
      out.push(tx("lab", X0 + 7, 16, (vi ? "điện áp" : "voltage") + " (V)", "start"));
      out.push(tx("lab", X1 + 8, Y0 + 32, (vi ? "điện tích đã đi hết vòng" : "charge gone round") + " (Ah)", "end"));
      out.push(path("ref", curve(rest, 0, Math.max(0.985, s))), path("alt", curve(load, 0, end)));
      if (s > 0) out.push(path("path", low));
      out.push('<circle class="dot-a" cx="' + f(sx(m.q)) + '" cy="' + f(sy(m.V)) + '" r="4"/>');
      out.push(tx("lab", sx(2.02), sy(rest(2.02 / Q0)) - 9, vi ? "lúc nghỉ" : "at rest", "start"));
      if (m.q > 0.75) out.push(tx("lab", sx(m.q / 2), sy(0.3), t.num(m.work, 1) + " kJ"));
      return out.join("");
    },
  };
})());
