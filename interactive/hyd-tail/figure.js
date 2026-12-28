/* Q2, chapter 8, fig:hyd-runaway. The solution u of -u'' + (l(l+1)/rho^2 - 2/rho) u = e u that starts as rho^(l+1) at the
   proton, for any energy e. A level -1/n^2 with n > l has a tail. Every other energy runs away, up or down. */
phbFigure("hyd-tail", (function () {
  var W = 420, HT = 214, X0 = 92, X1 = 406, Y0 = 104, UP = 74, END = 30, LX = 42, LTOP = 22, LBOT = 192, LOW = -1.15, H = 0.01;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(x, y, s, a) {
    return '<text class="lab" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (a || "middle") + '">' + s + "</text>";
  }
  function level(e, l) {
    var n = Math.round(1 / Math.sqrt(-e));
    return n > l && Math.abs(e + 1 / (n * n)) < 1e-9 ? n : 0;
  }
  function exact(n, l) {
    var c = [1], k, out = [], r, s, i;
    for (k = 0; k < n - l - 1; k++) c.push(2 * ((k + l + 1) / n - 1) / ((k + 1) * (k + 2 * l + 2)) * c[k]);
    for (i = 0; i <= END * 20; i++) {
      r = i / 20; s = 0;
      for (k = c.length - 1; k >= 0; k--) s = s * r + c[k];
      out.push([r, s * Math.pow(r, l + 1) * Math.exp(-r / n)]);
    }
    return out;
  }
  function solve(e, l) {
    var n = level(e, l);
    if (n) return exact(n, l);
    var c = [1], j, r = H, u = 0, v = 0, out = [[0, 0]], i = 1;
    for (j = 1; j < 10; j++) c.push((-2 * c[j - 1] - (j > 1 ? e * c[j - 2] : 0)) / ((j + l + 1) * (j + l) - l * (l + 1)));
    for (j = 0; j < 10; j++) { u += c[j] * Math.pow(r, j + l + 1); v += c[j] * (j + l + 1) * Math.pow(r, j + l); }
    function g(x) { return l * (l + 1) / (x * x) - 2 / x - e; }
    while (r < END && Math.abs(u) < 1e4) {
      if (i % 5 === 0) out.push([r, u]);
      var k1 = v, m1 = g(r) * u, k2 = v + H / 2 * m1, m2 = g(r + H / 2) * (u + H / 2 * k1);
      var k3 = v + H / 2 * m2, m3 = g(r + H / 2) * (u + H / 2 * k2), k4 = v + H * m3, m4 = g(r + H) * (u + H * k3);
      u += H / 6 * (k1 + 2 * k2 + 2 * k3 + k4); v += H / 6 * (m1 + 2 * m2 + 2 * m3 + m4); i++; r = i * H;
    }
    out.push([r, u]);
    return out;
  }
  function ly(e) { return LTOP + (LBOT - LTOP) * e / LOW; }
  return {
    view: "0 0 " + W + " " + HT,
    model: function (v) {
      var p = solve(v.e, v.l), k = 0, i, n = level(v.e, v.l);
      for (i = 2; i < p.length; i++) if (p[i][1] * p[i - 1][1] < 0) k++;
      return { ev: 13.598 * v.e, nodes: n ? n - v.l - 1 : k, say: n ? "level" : p[p.length - 1][1] > 0 ? "up" : "down" };
    },
    draw: function (v, m, t) {
      var p = solve(v.e, v.l), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HT + '"/>'], top = 0, i, n, d = "", y;
      for (n = v.l + 1; n <= 3; n++) {
        out.push(ln("line", LX, ly(-1 / (n * n)), LX + 22, ly(-1 / (n * n))));
        out.push(tx(LX - 4, ly(-1 / (n * n)) + (n === 3 ? 0 : 4), "n = " + n, "end"));
      }
      out.push(ln("axis", LX, ly(0), LX + 22, ly(0)), tx(LX - 4, ly(0) + 1, "0", "end"));
      out.push('<circle class="fill-a" cx="' + f(LX + 11) + '" cy="' + f(ly(v.e)) + '" r="4"/>');
      out.push(ln("axis", X0, Y0, X1 + 8, Y0), ln("axis", X0, 14, X0, 196));
      for (i = 5; i <= END; i += 5) {
        out.push(ln("tick", X0 + (X1 - X0) * i / END, Y0 - 3, X0 + (X1 - X0) * i / END, Y0 + 3));
        if (i % 10 === 0) out.push(tx(X0 + (X1 - X0) * i / END, 210, i));
        out.push(ln("grid", X0 + (X1 - X0) * i / END, 14, X0 + (X1 - X0) * i / END, 196));
      }
      out.push('<text class="lab it" x="' + (X0 + 7) + '" y="22">u</text>', '<text class="lab it" x="' + (X1 + 8) + '" y="' + (Y0 - 6) + '" text-anchor="end">ρ</text>');
      for (i = 0; i < p.length && p[i][0] <= 2 / -v.e; i++) top = Math.max(top, Math.abs(p[i][1]));
      for (i = 0; i < p.length; i++) {
        y = Y0 - UP * p[i][1] / top;
        d += (d ? "L" : "M") + f(X0 + (X1 - X0) * p[i][0] / END) + " " + f(Math.max(14, Math.min(196, y)));
        if (y < 14 || y > 196) break;
      }
      out.push('<path class="path" fill="none" d="' + d + '"/>');
      return out.join("");
    },
  };
})());
