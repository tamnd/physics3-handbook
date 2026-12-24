/* B1, chapter 6, fig:cok-hotspots. The heating in the plane of the plate of a model oven 29 cm by 29 cm, as
   figs/B1/b1-06-hotspots.py: the modes (2, 4, 1) and (4, 2, 1) of a box 29 x 29 x 19 cm (Vollmer 2004), added with
   equal power and no fixed phase, so their heatings add:
       H(x, y) = sin^2(2 pi x/a) sin^2(4 pi y/a) + sin^2(4 pi x/a) sin^2(2 pi y/a),  a = 29 cm.
   The food fills the turntable, a disc of radius 13 cm (a model value) about the centre. The reader turns the
   turntable off or on and sets the angle that it has turned. With the turntable on, a part of the food at the place
   p from the centre is at R(phi) p after the turn phi, so the heating that it has had is the mean of H over the
   angles turned, taken at the midpoints of steps of at most 2°. H does not change when the plate turns by 90° about
   the centre, so a quarter turn already gives the mean round each circle, as many turns do. The map shows this heating in a grid of 36 x 36 cells, drawn where each
   part of the food sat at the start, darker where hotter, scaled to its own largest value. The readout gives the
   spread sigma/mean and the hottest over the mean of the cells in the disc. Right: the heating along the dashed
   diameter of the food, over the largest value of H, with the mean round each circle (many turns) dashed. */
phbFigure("cok-microwave", (function () {
  var W = 480, H = 240, A = 29, RT = 13, N = 36, PS = 6.2, PX0 = 22, PY0 = 32;
  var X0 = 270, X1 = 462, YT = 34, YB = 204;
  var CELLS = [], k, i, j, HMAX = 0;
  function heat(x, y) {
    var s2x = Math.pow(Math.sin(2 * Math.PI * x / A), 2), s4x = Math.pow(Math.sin(4 * Math.PI * x / A), 2);
    var s2y = Math.pow(Math.sin(2 * Math.PI * y / A), 2), s4y = Math.pow(Math.sin(4 * Math.PI * y / A), 2);
    return s2x * s4y + s4x * s2y;
  }
  for (i = 0; i <= 290; i++) for (j = 0; j <= 290; j++) HMAX = Math.max(HMAX, heat(A * i / 290, A * j / 290));
  for (i = 0; i < N; i++) for (j = 0; j < N; j++) {
    var cx = (i + 0.5) * A / N - A / 2, cy = (j + 0.5) * A / N - A / 2;
    if (cx * cx + cy * cy <= RT * RT) CELLS.push([i, j, cx, cy]);
  }
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function angles(on, deg) {
    if (!on || deg <= 0) return [0];
    var K = Math.ceil(deg / 2 - 1e-9), out = [], q;
    for (q = 0; q < K; q++) out.push(Math.PI / 180 * deg * (q + 0.5) / K);
    return out;
  }
  function got(dx, dy, ph) {           // the mean heating of the food at (dx, dy) from the centre
    var tot = 0, q, c, s;
    for (q = 0; q < ph.length; q++) {
      c = Math.cos(ph[q]); s = Math.sin(ph[q]);
      tot += heat(A / 2 + c * dx - s * dy, A / 2 + s * dx + c * dy);
    }
    return tot / ph.length;
  }
  function ring(r) {                   // the mean of H round the circle of radius r about the centre
    var tot = 0, q;
    for (q = 0; q < 144; q++) tot += heat(A / 2 + r * Math.cos(2 * Math.PI * q / 144), A / 2 + r * Math.sin(2 * Math.PI * q / 144));
    return tot / 144;
  }
  function PX(x) { return PX0 + PS * x; }
  function PY(y) { return PY0 + PS * (A - y); }
  function GX(u) { return X0 + (X1 - X0) * (u + RT) / (2 * RT); }
  function GY(h) { return YB - (YB - YT) * h; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var ph = angles(v.tt, v.ang), e = [], sum = 0, sq = 0, mx = 0, c, q;
      for (q = 0; q < CELLS.length; q++) {
        c = got(CELLS[q][2], CELLS[q][3], ph);
        e.push(c); sum += c; sq += c * c; if (c > mx) mx = c;
      }
      var mean = sum / CELLS.length, sd = Math.sqrt(Math.max(0, sq / CELLS.length - mean * mean));
      return { sp: 100 * sd / mean, pm: mx / mean, map: e, mx: mx, ph: ph, ang: v.ang,
        say: !v.tt ? "fixed" : v.ang < 0.5 ? "zero" : v.ang < 89.5 ? "part" : "ring" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", q;
      var cs = PS * A / N;
      // the plate: the heating of each cell of the food, the box, the edge of the turntable and the diameter
      for (q = 0; q < CELLS.length; q++) {
        var op = 0.85 * m.map[q] / m.mx;
        if (op < 0.02) continue;
        out.push('<rect class="fill-a" fill-opacity="' + op.toFixed(2) + '" x="' + f(PX(CELLS[q][0] * A / N)) + '" y="' +
          f(PY((CELLS[q][1] + 1) * A / N)) + '" width="' + f(cs + 0.3) + '" height="' + f(cs + 0.3) + '"/>');
      }
      out.push('<rect class="line" x="' + PX0 + '" y="' + PY0 + '" width="' + f(PS * A) + '" height="' + f(PS * A) + '"/>');
      out.push('<circle class="ref" cx="' + f(PX(A / 2)) + '" cy="' + f(PY(A / 2)) + '" r="' + f(PS * RT) + '"/>');
      var d = RT / Math.SQRT2;
      out.push(ln("muted", PX(A / 2 - d), PY(A / 2 - d), PX(A / 2 + d), PY(A / 2 + d)));
      out.push(tx("num", PX(A / 2 + d) + 4, PY(A / 2 + d) - 2, it("s"), "start"));
      out.push(tx("num", PX0, PY0 - 8, (vi ? "lò rộng " : "oven ") + A + " cm", "start"));
      out.push(tx("num", PX0 + PS * A, PY0 - 8, v.tt ? (vi ? "đĩa xoay quay " : "turntable turned ") + v.ang + "°" :
        (vi ? "đĩa xoay tắt" : "turntable off"), "end"));

      // the heating along the diameter of the food, and the mean round the circles
      for (q = 0; q <= 2; q++) out.push(ln("grid", X0, GY(0.5 * q), X1, GY(0.5 * q)));
      for (q = 0; q <= 2; q++) out.push(tx("num", X0 - 4, GY(0.5 * q) + 3.5, t.num(0.5 * q, q === 1 ? 1 : 0), "end"));
      for (q = -2; q <= 2; q++) {
        out.push(ln("tick", GX(6 * q), YB, GX(6 * q), YB + 3));
        out.push(tx("num", GX(6 * q), YB + 13, q < 0 ? "−" + (-6 * q) : String(6 * q)));
      }
      var a = [], b = [], u;
      for (q = 0; q <= 130; q++) {
        u = -RT + 2 * RT * q / 130;
        a.push(f(GX(u)) + "," + f(GY(got(u / Math.SQRT2, u / Math.SQRT2, m.ph) / HMAX)));
        b.push(f(GX(u)) + "," + f(GY(ring(Math.abs(u)) / HMAX)));
      }
      out.push('<polyline class="alt" points="' + b.join(" ") + '"/>');
      out.push('<polyline class="path" points="' + a.join(" ") + '"/>');
      out.push(ln("axis", X0, YB, X1, YB), ln("axis", X0, YB, X0, YT - 6));
      out.push(tx("num", X0 + 4, YT - 10, vi ? "sự làm nóng" : "heating", "start"));
      out.push(tx("lab", X1, YB + 28, it("s") + " (cm)", "end"));
      out.push(ln("alt", X1 - 86, YT - 14, X1 - 70, YT - 14), tx("num", X1, YT - 10, vi ? "nhiều vòng" : "many turns", "end"));
      return out.join("");
    },
  };
})());
