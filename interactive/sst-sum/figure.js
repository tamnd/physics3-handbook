/* Q2, chapter 2, fig:sst-slosh. An electron in a box of 1 nm with the parts a1 to a4 of the first four states. The
   parts are normalized to amplitudes c_n, the second clock starts p turns ahead, and each turns by E_n t/hbar
   (eq:sst-sum). Left: the density. Right: the four clocks, with hands as long as |c_n|. The mean place uses
   x_mn = -8 a m n/(pi^2 (m^2 - n^2)^2) for m + n odd. Same numbers as figs/Q2/_q2_02.py. */
phbFigure("sst-sum", (function () {
  var EPS = Math.pow(1.054571817e-34, 2) / (2 * 9.1093837139e-31) / 1.602176634e-19 * 1e18;   // hbar^2/2m, eV nm^2
  var H = 2 * Math.PI * 1.054571817e-34 / 1.602176634e-19 * 1e15, E1 = Math.PI * Math.PI * EPS;    // eV fs, eV
  var W = 420, HT = 226, X0 = 24, X1 = 250, Y0 = 200, Y1 = 34, DX = [306, 380], DY = [70, 160], R = 27;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">&#8203;</tspan>'; }
  function line(fn, x0, x1, n, sx, sy) {
    for (var d = "", k = 0, x; k <= n; k++) {
      x = x0 + (x1 - x0) * k / n;
      d += (k ? "L" : "M") + f(sx(x)) + " " + f(sy(fn(x)));
    }
    return d;
  }
  function arrow(c, hc, x1, y1, x2, y2) {
    var n = Math.hypot(x2 - x1, y2 - y1), h = 7, w = 3.2, ux, uy, bx, by;
    if (n < 9) return n < 1 ? "" : ln(c, x1, y1, x2, y2);
    ux = (x2 - x1) / n; uy = (y2 - y1) / n; bx = x2 - ux * h; by = y2 - uy * h;
    return ln(c, x1, y1, x2 - 6 * ux, y2 - 6 * uy) + '<polygon class="' + hc + '" points="' + f(x2) + "," + f(y2) +
      " " + f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function state(v) {
    var c = [v.a1, v.a2, v.a3, v.a4], s;
    s = Math.sqrt(c.reduce(function (q, x) { return q + x * x; }, 0));
    return c.map(function (x, k) {
      var n = k + 1, w = -2 * Math.PI * ((n === 2 ? v.p : 0) + n * n * E1 * v.t / H);
      return { r: s ? x / s : 0, w: w };
    });
  }
  function rho(c, x) {
    for (var re = 0, im = 0, k = 0, y; k < 4; k++) {
      y = Math.SQRT2 * Math.sin((k + 1) * Math.PI * x) * c[k].r;
      re += y * Math.cos(c[k].w); im += y * Math.sin(c[k].w);
    }
    return re * re + im * im;
  }

  return {
    view: "0 0 " + W + " " + HT,
    model: function (v) {
      var c = state(v), e = 0, x = 0.5, used = 0, odd = false, m, n;
      for (m = 0; m < 4; m++) {
        e += c[m].r * c[m].r * (m + 1) * (m + 1) * E1;
        used += c[m].r > 0 ? 1 : 0;
        for (n = m + 1; n < 4; n += 2) {
          if (c[m].r * c[n].r > 0) odd = true;
          x -= 2 * c[m].r * c[n].r * Math.cos(c[m].w - c[n].w) * 8 * (m + 1) * (n + 1) /
            Math.pow(Math.PI * ((m + 1) * (m + 1) - (n + 1) * (n + 1)), 2);
        }
      }
      if (!used) x = 0;
      return { e: e, x: x, say: !used ? "none" : used === 1 ? "one" : !odd ? "breathe" : v.t > 10.9 ? "back" :
        x < 0.45 ? "left" : x > 0.55 ? "right" : "middle" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HT + '"/>'];
      var c = state(v), d, k, cx, cy, a;
      function sx(x) { return X0 + (X1 - X0) * x; }
      function sy(y) { return Y0 - (Y0 - Y1) * y / 6.6; }
      d = line(function (x) { return rho(c, x); }, 0, 1, 200, sx, sy);
      out.push('<path class="soft" d="' + d + "L" + f(X1) + " " + f(Y0) + "L" + f(X0) + " " + f(Y0) + 'Z"/>');
      out.push('<path class="path" d="' + d + '"/>');
      out.push(ln("axis", X0, Y0, X1, Y0), ln("line", X0, Y0, X0, Y1), ln("line", X1, Y0, X1, Y1));
      out.push(tx("lab", X0, 20, vi ? "mật độ trong hộp" : "density in the box", "start"));
      out.push(tx("lab", 262, 20, vi ? "bốn chiếc đồng hồ" : "the four clocks", "start"));
      out.push(tx("num", X0, Y0 + 15, "0"), tx("num", X1, Y0 + 15, t.num(1, 0) + " nm"));
      if (m.say !== "none") {
        out.push(ln("ref", sx(m.x), Y0, sx(m.x), Y1), tx("lab", sx(m.x), Y0 + 15, "⟨" + it("x") + "⟩"));
      }
      for (k = 0; k < 4; k++) {
        cx = DX[k % 2]; cy = DY[k > 1 ? 1 : 0]; a = c[k].w;
        out.push('<circle class="muted" cx="' + f(cx) + '" cy="' + f(cy) + '" r="' + R + '"/>');
        out.push(arrow("path", "fill-a head", cx, cy, cx - R * c[k].r * Math.sin(a), cy - R * c[k].r * Math.cos(a)));
        out.push(tx("lab", cx, cy + R + 15, it("c") + sub(k + 1)));
      }
      return out.join("");
    },
  };
})());
