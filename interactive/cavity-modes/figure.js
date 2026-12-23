/* Q1, chapter 1, fig:cri-k-space. The modes of a cube of side L as the points (pi/L)(n_x, n_y, n_z) with whole
   n >= 1, and the sphere of radius K = R pi/L, where the reader sets R. Left: the slice k_z = pi/L of the still
   picture, which cuts the sphere in a quarter circle of radius sqrt(R^2 - 1) pi/L; the points inside are filled.
   Right: the number of points inside the whole sphere, counted as in figs/Q1/q1-01-mode-count.py, over the volume
   pi R^3/6 of one eighth of the sphere (eq:cri-mode-number without the factor 2 for the polarizations), against R
   from 2 to 40; the dot is the reader's R. The ratio is 0.58 at R = 5 and 0.94 at R = 40. */
phbFigure("cavity-modes", (function () {
  var W = 400, HT = 236, TOP = 30, BOT = 200, SIDE = BOT - TOP, LX = 26;
  var P = { x0: 236, x1: 390, a: 2, b: 40 };
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function isqrt(m) {                       // the largest whole q with q*q <= m, for m >= 0
    var q = Math.floor(Math.sqrt(m));
    while (q * q > m) q -= 1;
    while ((q + 1) * (q + 1) <= m) q += 1;
    return q;
  }
  function count(r) {
    var r2 = r * r, m = Math.floor(r), total = 0, i, j, rest;
    for (i = 1; i <= m; i++) {
      for (j = 1; j <= m; j++) {
        rest = r2 - i * i - j * j;
        if (rest >= 1) total += isqrt(Math.floor(rest));
      }
    }
    return total;
  }
  function vol(r) { return Math.PI * r * r * r / 6; }
  var CURVE = [];
  for (var s = 0; s <= 152; s++) { var rr = 2 + s * 0.25; CURVE.push([rr, count(rr) / vol(rr)]); }
  function qx(r) { return P.x0 + (P.x1 - P.x0) * (r - P.a) / (P.b - P.a); }
  function qy(q) { return BOT - SIDE * q; }

  return {
    view: "0 0 " + W + " " + HT,
    model: function (v) {
      var n = count(v.R), V = vol(v.R);
      return { N: n, V: V, ratio: n / V, say: "count" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HT + '"/>'], i, j;
      var span = Math.max(7, Math.ceil(v.R) + 1), sc = SIDE / (span + 0.6), rs = Math.sqrt(v.R * v.R - 1);
      var dr = Math.max(0.8, Math.min(2.6, sc * 0.28));
      function gx(a) { return LX + sc * a; }
      function gy(b) { return BOT - sc * b; }
      out.push(ln("axis", gx(0), gy(0), gx(span + 0.6), gy(0)), ln("axis", gx(0), gy(0), gx(0), gy(span + 0.6)));
      out.push(tx("lab", gx(span + 0.6), BOT + 16, it("k") + '<tspan class="sub it" dy="3">x</tspan>' +
        '<tspan dy="-3">\u200b</tspan>', "end"));
      out.push(tx("lab", gx(0) - 4, TOP - 10, it("k") + '<tspan class="sub it" dy="3">y</tspan>' +
        '<tspan dy="-3">\u200b</tspan>', "start"));
      var arc = [];
      for (i = 0; i <= 90; i++) {
        var a = Math.PI / 2 * i / 90, x = rs * Math.cos(a), y = rs * Math.sin(a);
        if (x <= span + 0.6 && y <= span + 0.6) arc.push(f(gx(x)) + "," + f(gy(y)));
      }
      out.push('<polyline class="path" points="' + arc.join(" ") + '"/>');
      for (i = 1; i <= span; i++) {
        for (j = 1; j <= span; j++) {
          var inside = i * i + j * j + 1 <= v.R * v.R;
          out.push('<circle class="' + (inside ? "dot" : "muted") + '" cx="' + f(gx(i)) + '" cy="' + f(gy(j)) +
            '" r="' + f(dr) + '"' + (inside ? "" : ' fill="none"') + "/>");
        }
      }
      out.push(tx("lab a", LX, BOT + 30, it("R") + " = " + it("KL") + "/π = " + t.num(v.R, 1), "start"));
      [10, 20, 30, 40].forEach(function (q) {
        out.push(ln("tick", qx(q), BOT, qx(q), BOT + 3), tx("num", qx(q), BOT + 13, String(q)));
      });
      [0, 0.5, 1].forEach(function (q) {
        out.push(ln("tick", P.x0 - 3, qy(q), P.x0, qy(q)), tx("num", P.x0 - 5, qy(q) + 3.5, t.num(q, 1), "end"));
      });
      out.push(ln("axis", P.x0, BOT, P.x1, BOT), ln("axis", P.x0, BOT, P.x0, TOP));
      out.push('<line class="ref" stroke-dasharray="4 3" x1="' + f(P.x0) + '" y1="' + f(qy(1)) + '" x2="' +
        f(P.x1) + '" y2="' + f(qy(1)) + '"/>');
      out.push('<polyline class="muted" fill="none" points="' + CURVE.map(function (p) {
        return f(qx(p[0])) + "," + f(qy(p[1]));
      }).join(" ") + '"/>');
      out.push('<circle class="dot-a" cx="' + f(qx(v.R)) + '" cy="' + f(qy(m.ratio)) + '" r="3.4"/>');
      out.push(tx("lab", P.x1, BOT + 30, it("R"), "end"));
      out.push(tx("lab", P.x0 - 4, TOP - 10, (t.lang === "vi" ? "số điểm" : "count") + " / (π" + it("R") +
        '<tspan class="sup" dy="-4">3</tspan><tspan dy="4">/6)</tspan>', "start"));
      return out.join("");
    },
  };
})());
