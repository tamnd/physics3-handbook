/* Q2, chapter 1, fig:wfn-arrows. The amplitudes of two slits as arrows at the place theta (mrad) of the screen, their
   sum, and the count. Bach and others 2013: slits 62 nm wide and 272 nm apart, electrons of 600 eV, 50.07 pm.
   The phase is delta = 2 pi d theta/lambda (eq:wfn-delta), and the count is 4 P1 cos^2(delta/2), P1 = 1 at the centre.
   Same numbers as figs/Q2/_q2_01.py. */
phbFigure("wfn-arrows", (function () {
  var LAM = 6.62607015e-34 / Math.sqrt(2 * 9.1093837139e-31 * 600 * 1.602176634e-19) * 1e12, D = 272, A = 62;
  var W = 420, H = 220, OX = 22, OY = 112, L = 74, X0 = 262, X1 = 408, Y0 = 188, Y1 = 36, T = 0.46;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function head(c, x2, y2, ux, uy) {
    var h = 7, w = 3.2, bx = x2 - ux * h, by = y2 - uy * h;
    return '<polygon class="' + c + '" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function arrow(c, hc, x1, y1, x2, y2) {
    var n = Math.hypot(x2 - x1, y2 - y1), ux, uy;
    if (n < 8) return n < 1 ? "" : ln(c, x1, y1, x2, y2);
    ux = (x2 - x1) / n; uy = (y2 - y1) / n;
    return ln(c, x1, y1, x2 - 6 * ux, y2 - 6 * uy) + head(hc, x2, y2, ux, uy);
  }

  function one(q) {
    var u = Math.PI * A * q / LAM;
    return Math.abs(u) < 1e-9 ? 1 : Math.pow(Math.sin(u) / u, 2);
  }
  function both(q) { return 4 * one(q) * Math.pow(Math.cos(Math.PI * D * q / LAM), 2); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = both(v.th), c = n / (4 * one(v.th));
      return { turn: D * v.th / LAM, n: n, sand: 2 * one(v.th), sum: Math.sqrt(n),
        say: v.th === 0 ? "centre" : c > 0.97 ? "bright" : c < 0.03 ? "dark" : n > 2 * one(v.th) ? "more" : "less" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, d, e;
      var r = L * Math.sqrt(one(v.th)), a = 2 * Math.PI * m.turn, px = OX + r, qx = px + r * Math.cos(a);
      var qy = OY - r * Math.sin(a), n = Math.hypot(qx - OX, qy - OY);
      function sx(q) { return X0 + (X1 - X0) * (q + T) / (2 * T); }
      function sy(q) { return Y0 - (Y0 - Y1) * q / 4.2; }
      out.push('<circle class="muted" cx="' + f(px) + '" cy="' + f(OY) + '" r="' + f(r) + '"/>');
      out.push(arrow("line", "fill-ink head", OX, OY, px, OY), arrow("line", "fill-ink head", px, OY, qx, qy));
      // the sum lies on the arrows when they are nearly parallel or opposite, and there it is moved down by up to 7 px
      var low = 7 * Math.max(0, Math.abs(Math.cos(a)) - 0.95) / 0.05;
      if (n > 1) out.push(arrow("path", "fill-a head", OX, OY + low, qx, qy + low));
      else out.push('<circle class="dot-a" cx="' + f(OX) + '" cy="' + f(OY) + '" r="3.5"/>');
      out.push(tx("lab", OX - 8, 16, vi ? "hai biên độ và tổng" : "two amplitudes and the sum", "start"));
      out.push(tx("lab", X0 - 22, 16, vi ? "số đếm trên màn" : "count on the screen", "start"));
      for (d = "", e = "", k = -230; k <= 230; k++) {
        d += (d ? "L" : "M") + f(sx(k / 500)) + " " + f(sy(both(k / 500)));
        e += (e ? "L" : "M") + f(sx(k / 500)) + " " + f(sy(2 * one(k / 500)));
      }
      [0, 2, 4].forEach(function (q) {
        out.push(ln("grid", X0, sy(q), X1, sy(q)), tx("num", X0 - 6, sy(q) + 4, t.num(q, 0), "end"));
      });
      out.push(ln("axis", X0, Y0, X1 + 6, Y0));
      [-0.4, 0, 0.4].forEach(function (q) {
        out.push(ln("tick", sx(q), Y0, sx(q), Y0 + 4), tx("num", sx(q), Y0 + 15, t.num(q, q ? 1 : 0)));
      });
      out.push(tx("lab", X1 + 6, Y0 + 29, it("θ") + " (mrad)", "end"));
      out.push('<path class="ref" d="' + e + '"/>', '<path class="path" d="' + d + '"/>');
      out.push('<circle class="dot" cx="' + f(sx(v.th)) + '" cy="' + f(sy(m.n)) + '" r="3.5"/>');
      return out.join("");
    },
  };
})());
