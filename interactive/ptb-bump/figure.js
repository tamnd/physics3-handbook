/* Q2, chapter 11, fig:ptb-bump. A box of 1 nm with an electron and a bump of the width 0.10 nm at the place x, with the height v
   in eV. The exact levels come from the wave that starts at the left wall: it has as many nodes as there are levels below.
   a is the shift of the level n in first order and e the exact one, both in meV. */
phbFigure("ptb-bump", (function () {
  var W = 440, HT = 230, PI = Math.PI, HB = 0.0380998, E1 = HB * PI * PI, B = 0.1, N = 200, X = 34, Y = 190, S = 160, H = 150;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function rho(n, x) { var s = Math.sin(n * PI * x); return 2 * s * s; }
  function share(n, x) { return B - Math.cos(2 * n * PI * x) * Math.sin(n * PI * B) / (n * PI); }
  function step(q) {
    var k = Math.sqrt(Math.abs(q) / HB), h = 1 / N;
    if (k < 1e-6) return [1, h, 0, 1];
    return q > 0 ? [Math.cos(k * h), Math.sin(k * h) / k, -k * Math.sin(k * h), Math.cos(k * h)] :
      [Math.cosh(k * h), Math.sinh(k * h) / k, k * Math.sinh(k * h), Math.cosh(k * h)];
  }
  function nodes(e, x, v) {
    var free = step(e), high = step(e - v), a = Math.round((x - B / 2) * N), b = Math.round((x + B / 2) * N);
    var u = 0, s = 1, n = 0, i, m, w;
    for (i = 0; i < N; i++) {
      m = i >= a && i < b ? high : free;
      w = m[0] * u + m[1] * s; s = m[2] * u + m[3] * s;
      if (u && w * u <= 0) n++;
      u = w;
    }
    return n;
  }
  function exact(n, x, v) {
    var a = n * n * E1, b = a + v, i, c;
    for (i = 0; i < 34; i++) { c = (a + b) / 2; if (nodes(c, x, v) >= n) b = c; else a = c; }
    return (a + b) / 2 - n * n * E1;
  }
  return {
    view: "0 0 " + W + " " + HT,
    model: function (v) {
      var s = share(v.n, v.x), e = exact(v.n, v.x, v.v);
      return { a: 1000 * v.v * s, e: 1000 * e,
        say: s < 0.03 ? "node" : Math.abs(v.v * s - e) > 0.1 * v.v * s ? "far" : s > 0.17 ? "top" : "mid" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HT + '"/>'], vi = t.lang === "vi";
      var a = v.x - B / 2, b = v.x + B / 2, g = H / 2.4, pts = [], red = [f(X + S * a) + "," + Y], i, x, y, px = 262, cw = 40;
      out.push('<rect class="fill-soft" x="' + f(X + S * a) + '" y="' + (Y - H) + '" width="' + f(S * B) + '" height="' + H + '"/>');
      for (i = 0; i <= 20; i++) { x = a + B * i / 20; red.push(f(X + S * x) + "," + f(Y - g * rho(v.n, x))); }
      red.push(f(X + S * b) + "," + Y);
      out.push('<polygon class="fill-a" fill-opacity="0.75" points="' + red.join(" ") + '"/>');
      for (i = 0; i <= 160; i++) pts.push(f(X + S * i / 160) + "," + f(Y - g * rho(v.n, i / 160)));
      out.push('<polyline class="line" fill="none" points="' + pts.join(" ") + '"/>');
      out.push(ln("axis", X, Y, X + S, Y), ln("axis", X, Y, X, Y - H), ln("axis", X + S, Y, X + S, Y - H));
      [0, 0.5, 1].forEach(function (q) { out.push(tx("num", X + S * q, Y + 14, t.num(q, q === 0.5 ? 1 : 0))); });
      [0, 1, 2].forEach(function (q) { out.push(tx("num", X - 5, Y - g * q + 4, t.num(q, 0), "end")); });
      out.push(tx("lab", X + S / 2, Y + 32, vi ? "vị trí x (nm)" : "place x (nm)"));
      out.push(tx("lab", X + S / 2, 14, (vi ? "mật độ, n = " : "density, n = ") + t.num(v.n, 0)));
      g = H / 0.22;
      out.push('<rect class="fill-soft" x="' + (px + cw * (v.n - 1)) + '" y="' + (Y - H) + '" width="' + cw + '" height="' + H + '"/>');
      [0, 0.1, 0.2].forEach(function (q) {
        out.push(ln("grid", px, Y - g * q, px + 4 * cw, Y - g * q), tx("num", px - 5, Y - g * q + 4, t.num(q, q ? 1 : 0), "end"));
      });
      out.push(ln("axis", px, Y, px + 4 * cw, Y), ln("axis", px, Y, px, Y - H));
      for (i = 1; i <= 4; i++) {
        x = px + cw * (i - 0.5); y = Y - g * share(i, v.x);
        out.push('<circle class="path" fill="none" cx="' + f(x) + '" cy="' + f(y) + '" r="6.5"/>');
        y = Y - g * exact(i, v.x, v.v) / v.v;
        out.push('<circle class="fill-ink" cx="' + f(x) + '" cy="' + f(y) + '" r="3"/>', tx("num", x, Y + 14, t.num(i, 0)));
      }
      out.push(tx("lab", px + 2 * cw, Y + 32, vi ? "mức n" : "level n"));
      out.push(tx("lab", px + 2 * cw, 14, vi ? "độ dịch chia cho chiều cao V" : "shift divided by the height V"));
      out.push('<circle class="path" fill="none" cx="' + (px + 4) + '" cy="27" r="5"/>', tx("num", px + 14, 31, vi ? "bậc một" : "first order", "start"));
      out.push('<circle class="fill-ink" cx="' + (px + 98) + '" cy="27" r="3"/>', tx("num", px + 106, 31, vi ? "chính xác" : "exact", "start"));
      return out.join("");
    },
  };
})());
