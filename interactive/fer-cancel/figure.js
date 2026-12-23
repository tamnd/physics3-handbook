/* F1, chapter 1, fig:fer-spread-vs-n. The factor of uncertainty of a product of n factors, each uncertain by the
   factor F, on a log axis, as figs/F1/f1-01-spread-vs-n.py: the worst case F^n (dashed, hollow dots) and the factor
   for independent errors, F^sqrt(n) (eq:fer-n-factors with F in place of 3, in the accent), for n from 1 to 8. The
   reader sets F and the number of factors n, which a ring marks on both curves with their values. The log axis ends
   at the power of ten above the worst case of eight factors, at least 10^4. At the start values, F = 3 and n = 5,
   the graph is the still picture. */
phbFigure("fer-cancel", (function () {
  var W = 340, H = 240, PX0 = 52, PX1 = 300, PYT = 26, PYB = 180, NMAX = 8;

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
  function sup(s) { return '<tspan class="sup" dy="-4">' + s + '</tspan><tspan dy="4">\u200b</tspan>'; }
  function lg(x) { return Math.log(x) / Math.LN10; }
  function poly(c, pts, extra) {
    return '<polyline class="' + c + '"' + (extra || "") + ' points="' +
      pts.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var worst = Math.pow(v.F, v.n), ind = Math.pow(v.F, Math.sqrt(v.n));
      return { worst: worst, ind: ind, ratio: worst / ind, top: Math.max(4, Math.ceil(lg(Math.pow(v.F, NMAX)) - 1e-9)),
        say: v.n === 1 ? "one" : "many" };
    },
    draw: function (v, m, t) {
      var en = t.lang !== "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i;
      var top = m.top, every = top <= 5 ? 1 : 2;
      function X(n) { return PX0 + (PX1 - PX0) * (n - 0.5) / NMAX; }
      function Y(y) { return PYB - (PYB - PYT) * lg(y) / top; }
      for (i = 0; i <= top; i++) {
        out.push(ln("grid", PX0, Y(Math.pow(10, i)), PX1, Y(Math.pow(10, i))));
        if (i % every === 0) {
          out.push(tx("num", PX0 - 4, Y(Math.pow(10, i)) + 3.5, i === 0 ? "1" : i === 1 ? "10" : "10" + sup(String(i)), "end"));
        }
      }
      for (i = 1; i <= NMAX; i++) out.push(ln("axis", X(i), PYB, X(i), PYB + 4), tx("num", X(i), PYB + 15, String(i)));
      out.push(ln("axis", PX0, PYB, PX1, PYB), ln("axis", PX0, PYB, PX0, PYT));
      out.push(tx("lab", PX0 + 4, PYT - 10, en ? "factor of uncertainty" : "hệ số bất định", "start"));
      out.push(tx("lab", PX1, PYB + 32, (en ? "number of factors " : "số thừa số ") + it("n"), "end"));
      var ns = [], wp = [], ip = [];
      for (i = 1; i <= NMAX; i++) { ns.push(i); wp.push([X(i), Y(Math.pow(v.F, i))]); ip.push([X(i), Y(Math.pow(v.F, Math.sqrt(i)))]); }
      out.push(poly("ref", wp), poly("path", ip, ' style="stroke-width:1.5"'));
      wp.forEach(function (p) { out.push('<circle class="body" cx="' + f(p[0]) + '" cy="' + f(p[1]) + '" r="2.4" style="stroke-width:1"/>'); });
      ip.forEach(function (p) { out.push('<circle class="dot-a" cx="' + f(p[0]) + '" cy="' + f(p[1]) + '" r="2.6"/>'); });
      // the names of the curves, as a key under the graph
      var Fs = t.num(v.F, v.F % 1 ? 1 : 0), ky = PYB + 52;
      out.push(ln("ref", 14, ky - 4, 36, ky - 4));
      out.push(tx("lab", 42, ky, (en ? "worst case, " : "xấu nhất, ") + Fs + sup(it("n")), "start"));
      out.push(ln("path", 172, ky - 4, 194, ky - 4, ' style="stroke-width:1.5"'));
      out.push(tx("lab a", 200, ky, (en ? "independent, " : "độc lập, ") + Fs + sup("√" + it("n")), "start"));
      function big(x) {
        if (x < 1e5) return t.num(x, x < 100 ? 1 : 0);
        var k = Math.floor(lg(x) + 1e-12);
        return t.num(x / Math.pow(10, k), 1) + " × 10" + sup(String(k));
      }
      // the reader's n: rings and values
      var q = [X(v.n), Y(m.worst)], r = [X(v.n), Y(m.ind)];
      out.push('<circle class="path" cx="' + f(q[0]) + '" cy="' + f(q[1]) + '" r="5"/>');
      out.push('<circle class="path" cx="' + f(r[0]) + '" cy="' + f(r[1]) + '" r="5"/>');
      if (v.n > 1) {
        out.push(tx("lab", q[0] - 8, q[1] - 4, big(m.worst), "end"));
        out.push(tx("lab", r[0] + 8, r[1] + 14, t.num(m.ind, 1), "start"));
      } else {
        out.push(tx("lab", q[0] + 8, q[1] - 6, t.num(m.worst, 1), "start"));
      }
      return out.join("");
    },
  };
})());
