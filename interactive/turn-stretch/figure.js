/* F4, chapter 1, fig:anf-turn-stretch. (a) A square of side s centred on z0 = x0 + i y0, with its bottom side
   h1 = s and its left side h2 = is (arrows). (b) Its image under w = z^2 (shaded, edges on 15 points each) and the
   image under the linear map w0 + f'(z0) h with f'(z0) = 2 z0 (dashed): a square stretched by |2 z0| and turned by
   arg 2 z0 (angle mark). The two differ by h^2, at most s^2/2 at the corners, so the curved image fits the dashed
   square better and better as s shrinks; at z0 = 0 the linear part is zero and only h^2 is left. (c) Its image under
   conj(z): a square of the same size, mirrored. Panels (a) and (c) keep one scale, 0.6 across; panel (b) is
   scaled to the image. At the start, z0 = 1 + 0.5i and s = 0.2, the picture is the still
   figs/F4/f4-01-turn-stretch.py: |2 + i| = 2.236 and 26.57 degrees. */
phbFigure("turn-stretch", (function () {
  var W = 432, H = 184, NE = 15;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sb(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  function pts(P, zs) { return zs.map(function (z) { return f(P.X(z[0])) + "," + f(P.Y(z[1])); }).join(" "); }
  function mul(a, b) { return [a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]]; }
  // a panel of side px at (x0, y0) on the page, showing the square of half-width h round the point c
  function panel(x0, y0, px, c, h) {
    var k = px / (2 * h);
    return {
      X: function (u) { return x0 + px / 2 + (u - c[0]) * k; },
      Y: function (v) { return y0 + px / 2 - (v - c[1]) * k; },
      x0: x0, y0: y0, px: px,
    };
  }
  function arrow(P, a, b) {
    var x1 = P.X(a[0]), y1 = P.Y(a[1]), x2 = P.X(b[0]), y2 = P.Y(b[1]);
    var d = Math.hypot(x2 - x1, y2 - y1) || 1, ux = (x2 - x1) / d, uy = (y2 - y1) / d;
    var bx = x2 - 6 * ux, by = y2 - 6 * uy;
    return ln("vel", x1, y1, bx, by) + '<polygon class="vel head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - 3 * uy) + "," + f(by + 3 * ux) + " " + f(bx + 3 * uy) + "," + f(by - 3 * ux) + '"/>';
  }
  function frame(P) {
    return '<rect class="grid" x="' + f(P.x0) + '" y="' + f(P.y0) + '" width="' + P.px + '" height="' + P.px + '"/>';
  }
  // the edge of the square of side s at z0, corner by corner from the lower left, NE points to a side
  function edge(z0, s) {
    var h = s / 2, c = [[-h, -h], [h, -h], [h, h], [-h, h]], out = [], i, j, a, b;
    for (i = 0; i < 4; i++) {
      a = c[i]; b = c[(i + 1) % 4];
      for (j = 0; j < NE; j++) {
        out.push([z0[0] + a[0] + (b[0] - a[0]) * j / NE, z0[1] + a[1] + (b[1] - a[1]) * j / NE]);
      }
    }
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x0 = Math.max(-1.5, Math.min(1.5, v.x0)), y0 = Math.max(-1.5, Math.min(1.5, v.y0));
      var s = Math.max(0.02, Math.min(0.5, v.s)), r = Math.hypot(x0, y0);
      return {
        x0: x0, y0: y0, s: s, stretch: 2 * r, turn: r > 0 ? Math.atan2(y0, x0) * 180 / Math.PI : 0, gap: s * s / 2,
        say: r < 0.01 ? "flat" : "turn",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var z0 = [m.x0, m.y0], s = m.s, D = [2 * m.x0, 2 * m.y0], w0 = mul(z0, z0), sq = edge(z0, s);
      var lo = [m.x0 - s / 2, m.y0 - s / 2], h1 = [s, 0], h2 = [0, s];
      function lin(h) { var d = mul(D, h); return [w0[0] + d[0], w0[1] + d[1]]; }
      // panel (a): the square, with h1 and h2
      var A = panel(8, 21, 120, z0, 0.3);
      out.push(frame(A), '<polygon class="soft" points="' + pts(A, sq) + '"/>');
      if (s >= 0.1) out.push(arrow(A, lo, [lo[0] + s, lo[1]]), arrow(A, lo, [lo[0], lo[1] + s]));
      out.push('<circle class="dot" cx="' + f(A.X(m.x0)) + '" cy="' + f(A.Y(m.y0)) + '" r="2"/>');
      out.push(tx("lab", A.X(m.x0) + 4, A.Y(m.y0) - 4, it("z") + sb("0"), "start"));
      out.push(tx("lab", A.X(lo[0] + s / 2), A.Y(lo[1]) + 13, it("h") + sb("1")));
      out.push(tx("lab", A.X(lo[0]) - 4, A.Y(lo[1] + s / 2) + 4, it("h") + sb("2"), "end"));
      out.push(tx("lab a", A.x0 + 4, A.y0 + 12, it("s") + " = " + t.num(s, 2), "start"));
      // panel (b): the image under z^2 and under the linear map
      var hb = 0.9 * m.stretch * s + 0.6 * s * s, B = panel(140, 6, 150, w0, hb);
      var img = sq.map(function (z) { return mul(z, z); });
      var ls = [[-s / 2, -s / 2], [s / 2, -s / 2], [s / 2, s / 2], [-s / 2, s / 2]].map(lin);
      out.push(frame(B), '<polygon class="soft" points="' + pts(B, img) + '"/>');
      out.push('<polygon class="alt" points="' + pts(B, ls) + '"/>');
      if (m.say === "turn") {
        var p0 = ls[0], p1 = ls[1], rr = 22, a1 = m.turn * Math.PI / 180, cx = B.X(p0[0]), cy = B.Y(p0[1]);
        out.push(ln("muted", cx, cy, cx + 30, cy), arrow(B, p0, p1), arrow(B, p0, ls[3]));
        out.push('<path class="muted" d="M' + f(cx + rr) + "," + f(cy) + " A" + rr + "," + rr + " 0 0 " +
          (a1 > 0 ? 0 : 1) + " " + f(cx + rr * Math.cos(a1)) + "," + f(cy - rr * Math.sin(a1)) + '"/>');
        out.push(tx("lab a", B.x0 + 4, B.y0 + 12, t.num(m.turn, 1) + "°", "start"));
      }
      out.push(tx("lab a", B.x0 + B.px - 4, B.y0 + B.px - 6, "|2" + it("z") + sb("0") + "|" + it("s") + " = " +
        t.num(m.stretch * s, 3), "end"));
      // panel (c): the image under the conjugate
      var C = panel(304, 21, 120, [m.x0, -m.y0], 0.3), cj = sq.map(function (z) { return [z[0], -z[1]]; });
      var clo = [lo[0], -lo[1]];
      out.push(frame(C), '<polygon class="soft" points="' + pts(C, cj) + '"/>');
      if (s >= 0.1) out.push(arrow(C, clo, [clo[0] + s, clo[1]]), arrow(C, clo, [clo[0], clo[1] - s]));
      out.push(tx("lab", C.X(clo[0] + s / 2), C.Y(clo[1]) - 6, it("h") + sb("1")));
      out.push(tx("lab", C.X(clo[0]) - 4, C.Y(clo[1] - s / 2) + 4, it("h") + sb("2"), "end"));
      var y1 = H - 8;
      out.push(tx("num", 68, y1, vi ? "một hình vuông nhỏ" : "a small square"));
      out.push(tx("num", 215, y1, (vi ? "qua " : "under ") + it("z") + "², " + (vi ? "và phần tuyến tính" :
        "and its linear part")));
      out.push(tx("num", 364, y1, vi ? "qua phép liên hợp" : "under the conjugate"));
      return out.join("");
    },
  };
})());
