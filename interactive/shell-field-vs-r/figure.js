/* M1, chapter 11, fig:shell-field-vs-r. (a) The thin shell, its centre and the test mass at the distance r, with the
   field at the test mass (the sum over 2000 rings), 40 px for GM/R^2. (b) The graph of figs/M1/m1-11-shell-field-vs-r.py:
   the shell theorem (0 inside, 1/r^2 outside, the jump at r = R dashed), the nine dots of the sums over 2000 rings of
   the still picture, and the reader's point. */
phbFigure("shell-field-vs-r", (function () {
  var XS = [0.2, 0.5, 0.8, 0.95, 1.05, 1.25, 1.6, 2.0, 2.6];
  var W = 380, H = 180, CX = 36, CY = 92, U = 30;             // (a): the centre of the shell at (CX, CY), U px for R
  var L = 192, R = 362, T = 26, B = 146;                      // (b): r/R from 0 to 3, g from 0 to 1.15 GM/R^2
  function X(x) { return L + (R - L) * x / 3; }
  function Y(g) { return B - (B - T) * g / 1.15; }
  // ring_field(z) of _m1_11.py: the pull toward the centre of 2000 rings of the shell (R = 1, M = 1, G = 1)
  function ring(z) {
    var n = 2000, tot = 0.0;
    for (var i = 0; i < n; i++) {
      var th = Math.PI * (i + 0.5) / n, dm = 1.0 * Math.sin(th) * (Math.PI / n) / 2;
      var zr = Math.cos(th), rho = Math.sin(th), s2 = (z - zr) * (z - zr) + rho * rho;
      tot += dm * (z - zr) / Math.pow(s2, 1.5);
    }
    return tot;
  }
  function theorem(r) { return r < 1 ? 0 : 1 / (r * r); }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sup(s) { return '<tspan class="sup" dy="-4">' + s + '</tspan><tspan dy="4">\u200a</tspan>'; }
  var DOTS = XS.map(function (x) {
    return '<circle class="dot" cx="' + f(X(x)) + '" cy="' + f(Y(ring(x))) + '" r="2.2"/>';
  }).join("");
  var CURVE = [];
  for (var k = 0; k <= 200; k++) { var x = 1 + 2 * k / 200; CURVE.push(f(X(x)) + "," + f(Y(1 / (x * x)))); }
  CURVE = '<polyline class="path" points="' + CURVE.join(" ") + '"/>';

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var g = ring(v.r);
      return { r: v.r, gsum: g, gs: Math.round(g * 1000) / 1000, gth: theorem(v.r),
        say: Math.abs(v.r - 1) < 1e-9 ? "jump" : v.r < 1 ? "inside" : "outside" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      // (a) the shell, the distance r and the field at the test mass
      var px = CX + U * v.r;
      out.push('<circle class="line" cx="' + CX + '" cy="' + CY + '" r="' + U + '"/>');
      out.push('<circle class="dot" cx="' + CX + '" cy="' + CY + '" r="1.8"/>');
      out.push(ln("ref", CX, CY + 44, px, CY + 44), ln("muted", CX, CY + 40, CX, CY + 48), ln("muted", px, CY + 40, px, CY + 48));
      out.push(tx("lab", (CX + px) / 2 + (v.r < 0.3 ? 12 : 0), CY + 58, it("r")));
      out.push(tx("num", CX, CY - U - 6, vi ? "vỏ cầu" : "shell"));
      var len = 40 * m.gsum;
      if (len > 10) {
        out.push(ln("force", px, CY, px - len + 6, CY), '<polygon class="force head" points="' + f(px - len) + "," +
          f(CY) + " " + f(px - len + 7) + "," + f(CY - 3.5) + " " + f(px - len + 7) + "," + f(CY + 3.5) + '"/>');
        out.push(tx("lab a", px - len / 2, CY - 8, it("g")));
      }
      out.push('<circle class="dot-a" cx="' + f(px) + '" cy="' + CY + '" r="3.6"/>');
      // (b) the graph
      [0, 0.5, 1, 1.5, 2, 2.5, 3].forEach(function (x) {
        out.push(ln("grid", X(x), T, X(x), B), ln("tick", X(x), B, X(x), B + 3),
          tx("num", X(x), B + 13, t.num(x, Number.isInteger(x) ? 0 : 1)));
      });
      [0, 0.25, 0.5, 0.75, 1].forEach(function (g) {
        out.push(ln("grid", L, Y(g), R, Y(g)), ln("tick", L - 3, Y(g), L, Y(g)),
          tx("num", L - 5, Y(g) + 3.5, t.num(g, g === 0 || g === 1 ? 0 : 2), "end"));
      });
      out.push(ln("axis", L, B, R + 6, B), ln("axis", L, B, L, T - 8));
      out.push(tx("lab", (L + R) / 2, B + 28, it("r") + "\u2009/\u2009" + it("R")));
      out.push(tx("lab", L + 4, T - 12, it("g") + "\u2009/\u2009(" + it("GM") + "/" + it("R") + sup("2") + ")", "start"));
      out.push(ln("path", X(0), Y(0), X(1), Y(0)), ln("ref", X(1), Y(0), X(1), Y(1)), CURVE, DOTS);
      out.push(tx("lab a", X(0.5), Y(0.1), it("g") + " = 0"));
      out.push(tx("lab a", X(1.95), Y(1 / (1.9 * 1.9)) - 8, it("GM") + "/" + it("r") + sup("2"), "start"));
      out.push(tx("num", X(1.3), Y(0.9), vi ? "chấm: tổng 2000 vòng" : "dots: 2000-ring sums", "start"));
      out.push(ln("ref", X(v.r), B, X(v.r), Y(m.gsum)));
      out.push('<circle class="dot-a" cx="' + f(X(v.r)) + '" cy="' + f(Y(m.gsum)) + '" r="3.6"/>');
      return out.join("");
    },
  };
})());
