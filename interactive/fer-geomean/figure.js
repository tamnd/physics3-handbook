/* F1, chapter 1, fig:fer-bounds-axes. Two bounds a and b of a guess and their two means, as
   figs/F1/f1-01-bounds-axes.py: (a) on a linear axis from 0, (b) on a log axis from 0.1 to 10 000. The reader sets
   lg a and lg b. The arithmetic mean (a + b)/2 is a hollow dot and the geometric mean sqrt(a b) a dot in the accent
   (sec The middle of two bounds). The geometric mean is the same factor sqrt(b/a) from each bound; the arithmetic
   mean is near the upper bound when b/a is large. The linear axis ends at the first of 1, 2 or 5 times a power of ten
   that holds the upper bound. At the start values, a = 10 and b = 1000, the graph is the still picture. */
phbFigure("fer-geomean", (function () {
  var W = 340, H = 196, X0 = 40, X1 = 300, YA = 72, YB = 158, LA = -1, LB = 4;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '"' + (extra || "") + ' x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) +
      '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  // the end of the linear axis: 1, 2 or 5 times a power of ten, at least the upper bound
  function top(hi) {
    var k = Math.floor(Math.log(hi) / Math.LN10 + 1e-9), p = Math.pow(10, k), m = [1, 2, 5, 10];
    for (var i = 0; i < m.length; i++) if (m[i] * p >= hi * (1 - 1e-12)) return m[i] * p;
    return 10 * p;
  }
  // a number as the text prints it: whole from 100 on, a space in groups of three from 10 000 on
  function word(x, t) {
    var s = t.num(x, x >= 100 || Math.abs(x - Math.round(x)) < 1e-9 ? 0 : x >= 1 ? 1 : 2);
    var i = s.search(/[.,]|$/), w = s.slice(0, i);
    if (w.length >= 5) w = w.replace(/\B(?=(\d{3})+$)/g, "\u2009");
    return w + s.slice(i);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = Math.pow(10, v.la), b = Math.pow(10, v.lb), lo = Math.min(a, b), hi = Math.max(a, b);
      var am = (lo + hi) / 2, gm = Math.sqrt(lo * hi);
      return { a: a, b: b, am: am, gm: gm, fg: gm / lo, fa: am / lo, fb: hi / am, end: top(hi),
        say: hi / lo < 1.0001 ? "equal" : "means" };
    },
    draw: function (v, m, t) {
      var en = t.lang !== "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var lo = Math.min(m.a, m.b), hi = Math.max(m.a, m.b);
      function panel(y, x, ticks, name) {
        out.push(ln("axis", X0 - 6, y, X1 + 14, y));
        out.push('<path class="fill-ink" d="M ' + f(X1 + 20) + " " + f(y) + " l -6 -3 l 0 6 z" + '"/>');
        ticks.forEach(function (k) {
          out.push(ln("axis", x(k[0]), y, x(k[0]), y + 4), tx("num", x(k[0]), y + 15, k[1]));
        });
        out.push('<rect class="fill-soft" x="' + f(x(lo)) + '" y="' + f(y - 3) + '" width="' +
          f(Math.max(x(hi) - x(lo), 1)) + '" height="6"/>');
        // the two means: stems up to their names, the geometric mean lower
        [[m.gm, 24, (en ? "geometric mean " : "trung bình nhân ") + word(m.gm, t), "lab a", "dot-a"],
          [m.am, 42, (en ? "arithmetic mean " : "trung bình cộng ") + word(m.am, t), "lab", "body"]].forEach(function (q) {
          var px = x(q[0]), lx = Math.min(Math.max(px, X0 + 52), X1 - 40);
          // the stem of the arithmetic mean is longer: keep the name of the geometric mean off it
          var pa = x(m.am), hw = 3.1 * q[2].length + 4;
          if (q[1] === 24 && Math.abs(pa - lx) < hw) {
            lx = pa > px ? pa - hw : pa + hw;
            if (lx - hw < 0 || lx + hw > W) lx = pa > px ? pa + hw : pa - hw;
          }
          out.push(ln("muted", px, y - 3, px, y - q[1] + 3));
          out.push(tx(q[3], lx, y - q[1], q[2]));
          out.push('<circle class="' + q[4] + '" cx="' + f(px) + '" cy="' + f(y) + '" r="' + (q[4] === "body" ? 2.6 : 3) + '"/>');
        });
        out.push(tx("lab", 4, y - 52, name, "start"));
      }
      var e = m.end;
      var lin = [];
      for (var i = 0; i <= 5; i++) lin.push([e * i / 5, word(e * i / 5, t)]);
      panel(YA, function (u) { return X0 + (X1 - X0) * u / e; }, lin, en ? "(a) linear axis" : "(a) trục tuyến tính");
      var logt = [];
      for (var k = LA; k <= LB; k++) logt.push([Math.pow(10, k), word(Math.pow(10, k), t)]);
      panel(YB, function (u) { return X0 + (X1 - X0) * (Math.log(u) / Math.LN10 - LA) / (LB - LA); }, logt,
        en ? "(b) log axis" : "(b) trục logarit");
      // the names of the bounds, under the numbers of the log axis
      var xa = X0 + (X1 - X0) * (v.la - LA) / (LB - LA), xb = X0 + (X1 - X0) * (v.lb - LA) / (LB - LA);
      var sa = it("a") + " = " + word(m.a, t), sb = it("b") + " = " + word(m.b, t);
      var l = v.la <= v.lb ? [xa, sa] : [xb, sb], r = v.la <= v.lb ? [xb, sb] : [xa, sa];
      var wl = 6.2 * (l[1].replace(/<[^>]+>/g, "").length), wr = 6.2 * (r[1].replace(/<[^>]+>/g, "").length);
      var cl = l[0], cr = r[0], need = (wl + wr) / 2 + 8;
      if (cr - cl < need) { var mid = (cl + cr) / 2; cl = mid - need / 2; cr = mid + need / 2; }
      if (cr > W - 4 - wr / 2) { cr = W - 4 - wr / 2; cl = Math.min(cl, cr - need); }
      if (cl < 4 + wl / 2) { cl = 4 + wl / 2; cr = Math.max(cr, cl + need); }
      out.push(tx("lab", cl, YB + 30, l[1]), tx("lab", cr, YB + 30, r[1]));
      return out.join("");
    },
  };
})());
