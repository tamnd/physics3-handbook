/* T1, chapter 2, fig:gas-box. Molecules in a box of 1 L (the side is 0.1 m) with a gauge on it. Each dot stands for 1e21
   molecules, so p = N k T/V (eq:gas-ideal-law). The first 24 dots and their arrows are those of panel (b) of the still
   program figs/T1/t1-02-box.py (random.Random(3)). The arrows grow as the root of T, and their root mean square at 300 K is the
   two-dimensional part, the root of 2/3, of v_rms = 517 m/s of nitrogen (eq:gas-vrms). The dots move in straight lines
   and bounce off the walls, and so do the arrows; they do not hit one another, as in the derivation of eq:gas-kinetic-pressure. */
phbFigure("gas-box", (function () {
  var K = 1.380649e-23, M = 4.6517e-26, L = 2, S = 78, BX = 34, BY = 30, UNIT = 422 / 0.2486;
  var W = 380, H = 214, GX = 292, GY = 112, GR = 44, PMAX = 500;
  // x, y and the two components of the arrow, in units where the side of the box is 2
  var D = [
    [0.55, 1.08, -0.19, 0.2], [1.21, 0.26, 0.32, 0.03], [0.59, 0.55, 0.24, -0.01], [1.57, 0.96, -0.12, -0.14],
    [1.23, 1.63, -0.3, -0.04], [0.82, 1.51, -0.32, 0.11], [1.64, 0.32, 0.13, 0.15], [1.01, 0.81, -0.16, 0.22],
    [1.61, 1.83, -0.09, -0.16], [0.3, 1.51, -0.15, 0.1], [1.24, 1.16, -0.26, -0.1], [0.18, 1.2, -0.11, -0.12],
    [1.5, 0.61, -0.13, 0.19], [0.23, 0.61, -0.03, 0.25], [1.68, 1.49, -0.02, 0.24], [0.93, 0.48, 0.05, 0.18],
    [0.2, 0.3, 0.08, 0.14], [0.56, 0.23, 0.16, 0.23], [0.63, 1.79, -0.23, 0.07], [0.9, 1.2, 0.21, 0.1],
    [1.81, 0.6, -0.06, 0.16], [0.96, 1.79, 0.2, -0.18], [1.84, 1.1, -0.18, -0.02], [0.88, 0.18, -0.14, 0.12],
    [1.41, 0.72, -0.16, 0.16], [1.23, 1.4, -0.02, -0.27], [1.34, 1.51, -0.12, 0.24], [1.57, 1.21, 0.09, 0.34],
    [0.72, 1.27, 0.27, 0.09], [1.1, 1.73, 0.02, 0.15], [0.69, 0.87, -0.08, -0.19], [1.49, 1.63, 0.34, 0.07],
    [1.12, 0.13, 0.13, 0.27], [0.44, 0.99, 0.24, -0.1], [0.97, 0.96, 0.25, 0.11], [0.93, 1.6, -0.2, -0.03],
    [0.34, 0.71, 0.19, -0.03], [0.2, 0.45, -0.15, 0.02], [0.52, 1.38, -0.04, 0.22], [0.47, 1.81, 0.2, 0.05],
    [1.2, 1.01, 0.04, 0.25], [1.66, 0.55, -0.21, -0.27], [0.64, 1.55, -0.14, -0.05], [1.16, 0.78, 0.28, 0.13],
    [1.35, 1.79, 0.15, 0.16], [1, 1.33, 0, 0.25], [0.48, 0.86, 0.3, -0.16], [1.75, 1.68, 0.17, -0.1],
    [1.08, 1.58, 0.2, -0.25], [1.01, 0.24, -0.08, 0.22], [0.82, 0.68, -0.25, 0.02], [0.37, 0.52, -0.08, 0.13],
    [0.35, 0.31, -0.09, -0.18], [0.34, 1.36, 0.17, -0.21], [1.22, 0.61, 0.26, -0.16], [1.62, 0.16, 0.3, -0.01],
    [1.01, 0.6, 0, 0.22], [1.41, 1.23, -0.23, 0], [0.86, 0.36, -0.21, 0.2], [0.13, 1.8, 0.24, 0.03]];

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  function rect(c, x, y, w, h) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"/>';
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  // an arrow of the class c from (x1, y1) to (x2, y2), with a head of the size h
  function arrow(c, x1, y1, x2, y2, h) {
    var dx = x2 - x1, dy = y2 - y1, r = Math.sqrt(dx * dx + dy * dy) || 1;
    dx *= h / r; dy *= h / r;
    return ln(c, x1, y1, x2 - dx, y2 - dy) + '<path class="' + c + ' head" d="M' + f(x2) + " " + f(y2) + "L" +
      f(x2 - dx - dy * 0.42) + " " + f(y2 - dy + dx * 0.42) + "L" + f(x2 - dx + dy * 0.42) + " " +
      f(y2 - dy - dx * 0.42) + 'Z"/>';
  }
  // the place on a line folded at the walls
  function fold(x) {
    var u = x % (2 * L);
    if (u < 0) u += 2 * L;
    return u > L ? 2 * L - u : u;
  }
  // the end of a needle for the pressure p: 0 at the lower left, PMAX at the lower right
  function dial(p, r) {
    var a = Math.PI * (225 - 270 * p / PMAX) / 180;
    return [GX + r * Math.cos(a), GY - r * Math.sin(a)];
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { p: v.n * 1e21 * K * v.T / 1e-3 / 1000, vrms: Math.sqrt(3 * K * v.T / M), n: v.n, T: v.T,
        say: v.T > 300 ? "hot" : v.T < 300 ? "cold" : v.n > 24 ? "more" : v.n < 24 ? "fewer" : "start" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, a, b;
      var g = Math.sqrt(v.T / 300);
      out.push(rect("body", BX, BY, L * S, L * S));
      D.slice(0, v.n).forEach(function (d) {
        var go = UNIT * 20e-6 * v.t, cut = [0, 1], q, i;
        // the place after a part s of the arrow, folded at the walls
        function at(s) {
          return [BX + S * fold(d[0] + d[2] * g * (go + s)), BY + S * (L - fold(d[1] + d[3] * g * (go + s)))];
        }
        [0, 1].forEach(function (j) {
          var a = d[j] + d[2 + j] * g * go, b = a + d[2 + j] * g, w = L * Math.ceil(Math.min(a, b) / L);
          if (w > Math.min(a, b) && w < Math.max(a, b)) cut.push((w - a) / (b - a));
        });
        cut.sort(function (a, b) { return a - b; });
        for (i = 1; i < cut.length; i++) {
          a = at(cut[i - 1]); b = at(cut[i]); q = Math.sqrt(Math.pow(b[0] - a[0], 2) + Math.pow(b[1] - a[1], 2));
          out.push(i < cut.length - 1 ? ln("force", a[0], a[1], b[0], b[1]) : arrow("force", a[0], a[1], b[0], b[1], Math.min(4, q)));
        }
        out.push(circ("dot", at(0)[0], at(0)[1], 2));
      });
      // the hose and the gauge
      out.push(ln("line", BX + L * S, GY, GX - GR, GY), circ("body", GX, GY, GR));
      for (k = 0; k <= PMAX; k += 100) {
        a = dial(k, GR - 6); b = dial(k, GR);
        out.push(ln("tick", a[0], a[1], b[0], b[1]));
        a = dial(k, GR + 12);
        out.push(tx("num", a[0], a[1] + 3.5, t.num(k, 0)));
      }
      a = dial(m.p, GR - 9);
      out.push(arrow("force", GX, GY, a[0], a[1], 7), circ("dot", GX, GY, 2.6));
      out.push(tx("lab a", GX, GY + GR + 22, t.num(m.p, 0) + " kPa"));
      out.push(tx("lab", GX, BY - 10, vi ? "áp suất" : "pressure"));
      out.push(tx("lab", BX + S, BY + L * S + 18, (vi ? "cạnh " : "side ") + t.num(0.1, 1) + " m"));
      return out.join("");
    },
  };
})());
