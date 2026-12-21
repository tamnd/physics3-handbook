/* M2, chapter 12, fig:itf-two-sources. Two speakers in phase at (0, d/2) and (0, -d/2), seen from above in a square
   4 m on a side; the axis x is the perpendicular bisector. With Delta = r2 - r1 the mean intensity is
   I/I1 = 2 + 2 cos(k Delta), drawn on a coarse grid of 48 by 48 cells in the bands of the still picture,
   figs/M2/m2-12-two-sources.py (cuts at 0.5, 1.5, 2.5 and 3.5), with the runs of a row in one band joined into one
   rectangle so that a move of a slider stays fast. Each line of one Delta is a hyperbola with the speakers as foci:
   loud lines Delta = n lambda solid, quiet lines Delta = (n + 1/2) lambda dashed. The live lines are red; the lines
   of the start values (1.00 m, 680 Hz) stay in grey. The names stand in the right margin where the bisector and the
   first quiet lines leave the square, at least 12 px apart. */
phbFigure("itf-two-sources", (function () {
  var V = 343, B = 2, G = 48, D0 = 1, F0 = 680, OP = [0, 0.1, 0.2, 0.3, 0.42];
  var W = 340, H = 254, PX = 4, PY = 4, SC = 57;   // the square, 4 m at 57 px/m

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function X(x) { return PX + SC * (x + B); }
  function Y(y) { return PY + SC * (B - y); }
  function counts(d, lam) {
    var r = d / lam;
    return { nl: 2 * Math.floor(r + 1e-9) + 1, nq: 2 * Math.floor(r + 0.5 + 1e-9) };
  }
  // the curve of one path difference D in the square, as polyline points; extra = the dash of a quiet line
  function line(c, D, d, extra) {
    var a = Math.abs(D) / 2, sg = D < 0 ? -1 : 1, b2 = d * d / 4 - a * a, pts = [], k;
    if (a < 1e-12) {
      pts = [f(X(-B)) + "," + f(Y(0)), f(X(B)) + "," + f(Y(0))];
    } else if (b2 < 1e-9) {
      pts = [f(X(0)) + "," + f(Y(sg * d / 2)), f(X(0)) + "," + f(Y(sg * B))];
    } else {
      var b = Math.sqrt(b2), xm = Math.min(B, b * Math.sqrt(B * B / (a * a) - 1)), U = Math.asinh(xm / b);
      for (k = 0; k <= 60; k++) {
        var u = -U + 2 * U * k / 60;
        pts.push(f(X(b * Math.sinh(u))) + "," + f(Y(sg * Math.min(B, a * Math.cosh(u)))));
      }
    }
    return '<polyline class="' + c + '"' + (extra || "") + ' points="' + pts.join(" ") + '"/>';
  }
  function family(cl, cq, d, lam, extra) {
    var out = [], n, r = d / lam;
    for (n = -Math.floor(r + 1e-9); n <= Math.floor(r + 1e-9); n++) out.push(line(cl, n * lam, d));
    for (n = 0; (n + 0.5) * lam <= d + 1e-9; n++) {
      out.push(line(cq, (n + 0.5) * lam, d, extra), line(cq, -(n + 0.5) * lam, d, extra));
    }
    return out;
  }
  // the height in the square where the first quiet line (Delta = lambda/2, the branch near S1) leaves it
  function quietEnd(d, lam) {
    var a = lam / 4, b2 = d * d / 4 - a * a;
    if (b2 < 1e-9) return B;
    return Math.min(B, a * Math.sqrt(1 + B * B / b2));
  }
  function spread(items, lo, hi) {
    items.sort(function (p, q) { return p.y - q.y; });
    var i;
    if (items.length) items[0].y = Math.max(items[0].y, lo);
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
      var lam = V / v.f, c = counts(v.d, lam), m = { lam: lam, dl: v.d / lam, nl: c.nl, nq: c.nq };
      if (c.nq > 0) {
        m.th1 = Math.asin(Math.min(1, lam / (2 * v.d))) * 180 / Math.PI;
        m.say = "lines";
      } else {
        m.th1 = 90;
        m.say = "none";
      }
      return m;
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, j;
      var k = 2 * Math.PI / m.lam, h = 2 * B / G, cw = SC * h;
      // the intensity in bands, one rectangle for each run of cells of one band in a row
      for (j = 0; j < G; j++) {
        var y = B - (j + 0.5) * h, yp = y + v.d / 2, ym = y - v.d / 2, run = -1, from = 0;
        for (i = 0; i <= G; i++) {
          var band = -1;
          if (i < G) {
            var x = -B + (i + 0.5) * h;
            var dlt = Math.sqrt(x * x + yp * yp) - Math.sqrt(x * x + ym * ym), I = 2 + 2 * Math.cos(k * dlt);
            band = I < 0.5 ? 0 : I < 1.5 ? 1 : I < 2.5 ? 2 : I < 3.5 ? 3 : 4;
          }
          if (band !== run) {
            if (run > 0) {
              out.push('<rect class="fill-a" fill-opacity="' + OP[run] + '" x="' + f(PX + from * cw) + '" y="' +
                f(PY + j * cw) + '" width="' + f((i - from) * cw + 0.3) + '" height="' + f(cw + 0.3) + '"/>');
            }
            run = band;
            from = i;
          }
        }
      }
      out.push('<rect class="muted" x="' + f(X(-B)) + '" y="' + f(Y(B)) + '" width="' + f(4 * SC) + '" height="' + f(4 * SC) + '"/>');
      var start = Math.abs(v.d - D0) < 1e-9 && v.f === F0, lam0 = V / F0;
      if (!start) out.push.apply(out, family("muted", "ref", D0, lam0));
      out.push.apply(out, family("path", "path", v.d, m.lam, ' stroke-dasharray="5 3"'));
      out.push('<circle class="dot" cx="' + f(X(0)) + '" cy="' + f(Y(v.d / 2)) + '" r="3.2"/>');
      out.push('<circle class="dot" cx="' + f(X(0)) + '" cy="' + f(Y(-v.d / 2)) + '" r="3.2"/>');
      out.push(tx("lab", X(0) - 6, Y(v.d / 2) + 4, '<tspan class="it">S</tspan><tspan class="sub" dy="3">1</tspan>', "end"));
      out.push(tx("lab", X(0) - 6, Y(-v.d / 2) + 4, '<tspan class="it">S</tspan><tspan class="sub" dy="3">2</tspan>', "end"));
      // a bar of 1 m under the square
      out.push(ln("axis", X(-B), Y(-B) + 9, X(-B + 1), Y(-B) + 9), ln("axis", X(-B), Y(-B) + 6, X(-B), Y(-B) + 12));
      out.push(ln("axis", X(-B + 1), Y(-B) + 6, X(-B + 1), Y(-B) + 12), tx("num", X(-B + 1) + 5, Y(-B) + 12.5, "1 m", "start"));
      // the names in the right margin
      var vi = t.lang === "vi", items = [{ y: Y(0), s: vi ? "âm to" : "loud", c: "num a" }];
      if (m.nq > 0) items.push({ y: Y(quietEnd(v.d, m.lam)), s: vi ? "âm nhỏ" : "quiet", c: "num a" });
      if (!start) items.push({ y: Y(quietEnd(D0, lam0)), s: '<tspan class="it">d</tspan> = 1' + (vi ? "," : ".") + "00 m, 680 Hz", c: "num" });
      spread(items, Y(B) + 4, Y(-B)).forEach(function (it) { out.push(tx(it.c, X(B) + 5, it.y + 3.5, it.s, "start")); });
      return out.join("");
    },
  };
})());
