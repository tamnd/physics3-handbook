/* Q2, chapter 10, fig:idp-densities. Two particles in a box, one in the state a and one in the state b, on the plane of
   their places x1 and x2 (units of the box), and the density of their distance. s = 1 bosons, -1 fermions, 0 two that
   differ. r is the rms distance, p the chance to find both in the left half. */
phbFigure("idp-plane", (function () {
  var W = 440, HT = 226, N = 48, PI = Math.PI, X = 34, Y = 184, S = 160;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function wave(n, x) { return Math.SQRT2 * Math.sin(n * PI * x); }
  function rho(v, x, y) {
    var p = wave(v.a, x) * wave(v.b, y), q = wave(v.b, x) * wave(v.a, y);
    if (v.a === v.b) return v.s < 0 ? 0 : p * p;
    return v.s ? (p + v.s * q) * (p + v.s * q) / 2 : p * p;
  }
  function spread(v, d) {
    var n = 80, h = (1 - d) / n, t = 0, i, x;
    for (i = 0; i < n; i++) { x = (i + 0.5) * h; t += rho(v, x, x + d) + rho(v, x + d, x); }
    return t * h;
  }
  return {
    view: "0 0 " + W + " " + HT,
    model: function (v) {
      var a = v.a, b = v.b, same = a === b, xab = 0, o = 0, w;
      if (same && v.s < 0) return { r: 0, p: 0, say: "none" };
      if (!same) {
        if ((a - b) % 2) xab = 8 * a * b / (PI * PI * (a * a - b * b) * (a * a - b * b));
        o = (Math.sin((a - b) * PI / 2) / (a - b) - Math.sin((a + b) * PI / 2) / (a + b)) / PI;
      }
      w = 2 / 3 - 1 / (2 * PI * PI) * (1 / (a * a) + 1 / (b * b)) - 0.5 - 2 * v.s * xab * xab;
      return { r: Math.sqrt(w), p: 0.25 + v.s * o * o, say: same ? "same" : v.s > 0 ? "plus" : v.s < 0 ? "minus" : "differ" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HT + '"/>'], vi = t.lang === "vi";
      var i, j, k, q, h = S / N, run, top = 0, g = [], pts = [], px = 262, pw = 160, ph = 32;
      for (j = 0; j < N; j++) {
        g.push([]);
        for (i = 0; i < N; i++) { q = rho(v, (i + 0.5) / N, (j + 0.5) / N); g[j].push(q); top = Math.max(top, q); }
      }
      for (j = 0; j < N; j++) for (i = 0; i < N; i = run) {
        k = top ? Math.round(12 * g[j][i] / top) : 0;
        for (run = i + 1; run < N && (top ? Math.round(12 * g[j][run] / top) : 0) === k; run++);
        if (k) out.push('<rect class="fill-ink" fill-opacity="' + f(0.88 * k / 12) + '" x="' + f(X + i * h) + '" y="' +
          f(Y - (j + 1) * h) + '" width="' + f((run - i) * h) + '" height="' + f(h) + '"/>');
      }
      out.push(ln("axis", X, Y, X + S, Y), ln("axis", X, Y, X, Y - S), ln("axis", X + S, Y, X + S, Y - S));
      out.push(ln("axis", X, Y - S, X + S, Y - S));
      out.push('<line class="ref" stroke-dasharray="4 3" x1="' + X + '" y1="' + Y + '" x2="' + (X + S) + '" y2="' +
        (Y - S) + '"/>');
      [0, 0.5, 1].forEach(function (x) {
        var s = t.num(x, x === 0.5 ? 1 : 0);
        out.push(tx("num", X + S * x, Y + 14, s), tx("num", X - 5, Y - S * x + 4, s, "end"));
        out.push(ln("grid", px + pw * x, Y, px + pw * x, Y - S), tx("num", px + pw * x, Y + 14, s));
      });
      out.push(tx("lab", X + S / 2, Y + 32, vi ? "vị trí x₁ của hạt thứ nhất" : "place x₁ of the first one"));
      out.push('<text class="lab" text-anchor="middle" transform="translate(11 ' + (Y - S / 2) + ') rotate(-90)">' +
        (vi ? "vị trí x₂ của hạt thứ hai" : "place x₂ of the second one") + "</text>");
      [0, 1, 2, 3, 4].forEach(function (y) {
        out.push(ln("grid", px, Y - ph * y, px + pw, Y - ph * y), tx("num", px - 5, Y - ph * y + 4, t.num(y, 0), "end"));
      });
      for (i = 0; i <= 80; i++) pts.push(f(px + pw * i / 80) + "," + f(Y - ph * spread(v, i / 80)));
      out.push(ln("axis", px, Y, px + pw, Y), ln("axis", px, Y, px, Y - S));
      out.push('<polyline class="path" fill="none" points="' + pts.join(" ") + '"/>');
      out.push(tx("lab", px + pw / 2, Y + 32, vi ? "khoảng cách giữa hai hạt" : "distance of the two"));
      out.push(tx("lab", px + pw / 2, 13, vi ? "mật độ xác suất" : "probability density"));
      return out.join("");
    },
  };
})());
