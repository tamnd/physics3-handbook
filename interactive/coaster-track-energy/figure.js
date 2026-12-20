/* M1, chapter 6, fig:coaster-track-energy. The track of figs/M1/m1-06-coaster-track-energy.py: cosine pieces between
   the knots, with heights in units of the start height h_0 and the horizontal place x from 0 to 6.2 in units of the
   drawing, where h_0 is 1.9 units. Friction turns the share "loss" of E_0 = m g h_0 into internal energy over the
   whole track, in proportion to the length of the path; arclen() sums the path over the same 600 steps as the still
   program. So U = y(x), E_int = loss s(x)/s_total and K = 1 - U - E_int, as shares of E_0. A car that starts from rest
   at a flat top with friction needs a nudge: in the first 3 cm of the drawing the friction would take up to 0.03 % of
   E_0 more than the height gives, and the model shows K = 0 there. Above, the track and the car; below the car, its
   three bars with the dashed level of E_0. */
phbFigure("coaster-track-energy", (function () {
  var KNOTS = [[0, 1], [1.3, 0.08], [2.6, 0.66], [3.7, 0.22], [4.9, 0.48], [6.2, 0.04]], HU = 1.9, XE = 6.2, N = 600;
  var W = 360, H = 236, L = 20, R = 320, TB = 110, TH = 92, BB = 216, BH = 88, BW = 14, BG = 6;   // TH: the same scale across and up as the still
  function y(x) {
    for (var i = 0; i + 1 < KNOTS.length; i++) {
      var a = KNOTS[i], b = KNOTS[i + 1];
      if (a[0] <= x && x <= b[0]) return a[1] + (b[1] - a[1]) * (1 - Math.cos(Math.PI * (x - a[0]) / (b[0] - a[0]))) / 2;
    }
    return KNOTS[KNOTS.length - 1][1];
  }
  var XS = [], S = [0];   // the path length up to each step, as in arclen() of the still program
  for (var i = 0; i <= N; i++) XS.push(XE * i / N);
  for (i = 1; i <= N; i++) S.push(S[i - 1] + Math.hypot(XS[i] - XS[i - 1], HU * (y(XS[i]) - y(XS[i - 1]))));
  function arclen(x) { var j = 0; while (j < N && XS[j + 1] <= x) j++; return S[j]; }
  function PX(x) { return L + (R - L) * x / XE; }
  function PY(h) { return TB - TH * h; }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function sym(s, i) { return '<tspan class="it">' + s + "</tspan>" + (i ? '<tspan class="sub" dy="3">' + i + "</tspan>" : ""); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = XE * v.pos / 100, u = y(x), e = v.loss / 100 * arclen(x) / S[N], k = Math.max(0, 1 - u - e);
      return { x: x, k: 100 * k, u: 100 * u, e: 100 * e, ku: 100 * (k + u), say: v.pos === 0 ? "top" : v.loss === 0 ? "smooth" : "rough" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, pts = [];
      // the track over its base line
      out.push(ln("muted", L - 6, TB, R + 6, TB));
      for (k = 0; k <= 240; k++) pts.push(f(PX(XE * k / 240)) + "," + f(PY(y(XE * k / 240))));
      out.push('<polyline class="line" points="' + pts.join(" ") + '"/>');
      // the car, a block just over the track (clear of it in the dips), turned with its slope
      var cx = PX(m.x), cy = PY(m.u / 100), dx = 1e-3;
      var x0 = Math.max(0, m.x - dx), x1 = Math.min(XE, m.x + dx);
      var ang = Math.atan2(PY(y(x1)) - PY(y(x0)), PX(x1) - PX(x0)) * 180 / Math.PI;
      out.push('<rect class="soft" x="' + f(cx - 8) + '" y="' + f(cy - 14) + '" width="16" height="10" transform="rotate(' +
        f(ang) + " " + f(cx) + " " + f(cy) + ')"/>');
      // the bars under the car: K, U and E_int as shares of E_0, and the dashed level of E_0
      var gx = Math.min(Math.max(cx - (3 * BW + 2 * BG) / 2, L), R - 3 * BW - 2 * BG);
      out.push(ln("ref", L - 6, BB - BH, R + 6, BB - BH), tx("lab", R + 9, BB - BH + 4, sym("E", "0"), "start"));
      out.push(ln("axis", L - 6, BB, R + 6, BB));
      [[m.k, "fill-a", sym("K")], [m.u, "fill-ink", sym("U")], [m.e, "fill-grid", sym("E", "int")]].forEach(function (b, j) {
        var bx = gx + j * (BW + BG), h = BH * b[0] / 100;
        if (h > 0.05) {
          out.push('<rect class="' + b[1] + '" x="' + f(bx) + '" y="' + f(BB - h) + '" width="' + BW + '" height="' + f(h) + '"/>');
          if (j === 2) out.push('<rect class="muted" x="' + f(bx) + '" y="' + f(BB - h) + '" width="' + BW + '" height="' + f(h) + '"/>');
        }
        out.push(tx(j === 0 ? "lab a" : "lab", bx + BW / 2, BB + 13, b[2]));
      });
      return out.join("");
    },
  };
})());
