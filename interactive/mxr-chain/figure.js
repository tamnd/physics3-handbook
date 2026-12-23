/* T1, chapter 11, fig:mxr-chain. A toy chain of N = 20 links, each to the right or the left (sec:mxr-rubber).
   With n links to the right the ends lie 2n - N links apart, and the number of shapes is the binomial
   Omega = N!/(n! (N - n)!). The left side draws one such shape, with its links to the left spread evenly along
   the chain and each link a little below the one before. The right side plots Omega for n = 10 to 20 on a scale
   of powers of ten and marks the n of the slider. At the start value, n = 10, Omega = 184756, as in the still
   picture figs/T1/t1-11-chain.py; at n = 20 there is one shape. */
phbFigure("mxr-chain", (function () {
  var W = 420, H = 230, N = 20, LX = 9, DY = 8.5, OX = 30, OY = 34, X0 = 262, X1 = 400, Y0 = 200, Y1 = 40;
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function poly(c, pts) {
    return '<polygon class="' + c + '" points="' + pts.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") +
      '"/>';
  }
  // a broad arrow of width w along y from (x, y0) to (x, y1), up or down, with a head of length h
  function vband(c, x, y0, y1, w) {
    var s = y1 > y0 ? 1 : -1, h = Math.min(10, 0.4 * Math.abs(y1 - y0)), e = w / 2 + 4, yb = y1 - s * h;
    return poly(c, [[x - w / 2, y0], [x + w / 2, y0], [x + w / 2, yb], [x + e, yb], [x, y1], [x - e, yb],
      [x - w / 2, yb]]);
  }
  // a broad arrow of width w along x from (x0, y) to (x1, y), left or right
  function hband(c, x0, x1, y, w) {
    var s = x1 > x0 ? 1 : -1, h = Math.min(10, 0.4 * Math.abs(x1 - x0)), e = w / 2 + 4, xb = x1 - s * h;
    return poly(c, [[x0, y - w / 2], [xb, y - w / 2], [xb, y - e], [x1, y], [xb, y + e], [xb, y + w / 2],
      [x0, y + w / 2]]);
  }
  function omega(n) {
    var r = 1, k;
    for (k = 1; k <= n; k++) r = r * (N - n + k) / k;
    return Math.round(r);
  }
  function px(n) { return X0 + (X1 - X0) * (n - 10) / 10; }
  function py(lg) { return Y0 - (Y0 - Y1) * lg / 6; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var om = omega(v.n);
      return { omega: om, lnomega: Math.log(om), ends: 2 * v.n - N, say: "chain" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var nl = N - v.n, x = OX, y = OY, i, s, k, lg;
      for (i = 0; i < N; i++) {
        s = Math.floor((i + 1) * nl / N) > Math.floor(i * nl / N) ? -1 : 1;
        if (i) out.push('<line class="ref" x1="' + f(x) + '" y1="' + f(y - DY) + '" x2="' + f(x) + '" y2="' + f(y) + '"/>');
        out.push('<line class="' + (s > 0 ? "path" : "line") + '" x1="' + f(x) + '" y1="' + f(y) + '" x2="' +
          f(x + s * LX) + '" y2="' + f(y) + '"/>');
        out.push(poly(s > 0 ? "head" : "fill-ink", [[x + s * LX, y], [x + s * (LX - 4), y - 2.5], [x + s * (LX - 4), y + 2.5]]));
        x += s * LX;
        y += DY;
      }
      out.push('<circle class="dot" cx="' + OX + '" cy="' + OY + '" r="2.5"/>');
      out.push('<circle class="dot" cx="' + f(x) + '" cy="' + f(y - DY) + '" r="2.5"/>');
      out.push('<line class="ref" x1="' + OX + '" y1="' + f(y + 4) + '" x2="' + f(Math.max(x, OX + 0.01)) + '" y2="' +
        f(y + 4) + '"/>');
      out.push(tx("lab", OX, 20, (vi ? "các đầu cách nhau " : "ends apart ") + m.ends + (vi ? " mắt" : " links"), "start"));
      for (k = 0; k <= 6; k++) {
        out.push('<line class="grid" x1="' + X0 + '" y1="' + f(py(k)) + '" x2="' + X1 + '" y2="' + f(py(k)) + '"/>');
        out.push(tx("num", X0 - 6, py(k) + 3, k ? "10" + (k > 1 ? '<tspan class="sup" dy="-4">' + k + "</tspan>" : "") : "1", "end"));
      }
      for (k = 10; k <= 20; k += 2) {
        out.push('<line class="tick" x1="' + f(px(k)) + '" y1="' + Y0 + '" x2="' + f(px(k)) + '" y2="' + (Y0 + 4) + '"/>');
        out.push(tx("num", px(k), Y0 + 15, String(k)));
      }
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + (X1 + 8) + '" y2="' + Y0 + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + (Y1 - 8) + '"/>');
      out.push(tx("lab", X1 + 8, Y0 + 28, it("n"), "end"));
      out.push(tx("lab", X0 + 6, Y1 - 8, "Ω", "start"));
      for (k = 10; k <= 20; k++) {
        lg = Math.log(omega(k)) / Math.LN10;
        out.push('<circle class="' + (k === v.n ? "dot-a" : "dot") + '" cx="' + f(px(k)) + '" cy="' + f(py(lg)) + '" r="' +
          (k === v.n ? 4 : 2.5) + '"/>');
      }
      out.push(tx("lab a", X1, 22, "Ω = " + m.omega, "end"));
      return out.join("");
    },
  };
})());
