/* E1, chapter 1, fig:chg-superposition. The test charge q = +1 at (x, y) feels F1 from q1 = +2 at (0, 0), away from
   q1, and F2 from q2 = -2 at (6, 0), towards q2, each of size |q qi|/ri^2 (k = 1, as in the still program
   figs/E1/e1-01-superposition.py). The sum F is drawn tip to tail and as the diagonal of the dashed parallelogram.
   The arrows use the scale of the still picture, 15 units of length for a force of 1; when the longest arrow would
   pass 2.6 units, all the arrows shrink together to keep it inside the frame. At q = (2.5, 3) it is the still
   picture. */
phbFigure("superposition-drag", (function () {
  var Q1 = [0, 0], Q2 = [6, 0], C1 = 2, C2 = -2;
  var W = 300, H = 244, U = 30, OX = 34, OY = 207, MAXL = 2.6;

  function f(x) { return Number(x).toFixed(2); }
  function X(x) { return OX + U * x; }
  function Y(y) { return OY - U * y; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  // the class of an arrow head: the classes of thin lines have no fill, so their heads take the ink or the accent
  function headClass(c) {
    if (/vel|force|fill/.test(c)) return c + " head";
    return (/path/.test(c) ? "fill-a" : "fill-ink") + " head";
  }
  function arrow(c, x1, y1, x2, y2) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1));
    if (n < 1) return "";
    var ux = (x2 - x1) / n, uy = (y2 - y1) / n, h = Math.min(7, 0.5 * n), w = 3.2, bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + headClass(c) + '" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function force(qa, pa, pb) {   // the force on +1 at pb from qa at pa
    var dx = pb[0] - pa[0], dy = pb[1] - pa[1], r = Math.sqrt(dx * dx + dy * dy), s = qa / (r * r);
    return [s * dx / r, s * dy / r];
  }
  // a label just beyond the tip of an arrow, pushed sideways by side * 11 px when two arrows lie close together
  function tag(x1, y1, x2, y2, s, c, side) {
    var n = Math.max(1, Math.hypot(x2 - x1, y2 - y1)), ux = (x2 - x1) / n, uy = (y2 - y1) / n;
    var lx = 9 * ux - 11 * side * uy, ly = 9 * uy + 11 * side * ux;
    var a = lx > 4 ? "start" : (lx < -4 ? "end" : "middle");
    return tx(c, x2 + lx, y2 + ly + 4 + 3 * (ly > 0 ? 1 : -1) * Math.min(1, Math.abs(ly) / 9), s, a);
  }
  function charge(p, r, sign) {
    return '<circle class="body" cx="' + f(X(p[0])) + '" cy="' + f(Y(p[1])) + '" r="' + f(r) + '"/>' +
      tx("lab", X(p[0]), Y(p[1]) + 4.5, sign > 0 ? "+" : "−");
  }
  function vec(name, sub) {
    return '<tspan font-weight="bold">' + name + "</tspan>" + (sub ? '<tspan class="sub" dy="3">' + sub +
      '</tspan><tspan dy="-3">\u200b</tspan>' : "");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = [v.x, v.y], a = force(C1, Q1, p), b = force(C2, Q2, p), s = [a[0] + b[0], a[1] + b[1]];
      return {
        F1: Math.hypot(a[0], a[1]), F2: Math.hypot(b[0], b[1]), F: Math.hypot(s[0], s[1]),
        ang: Math.atan2(s[1], s[0]) * 180 / Math.PI, say: "sum",
      };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var p = [v.x, v.y], a = force(C1, Q1, p), b = force(C2, Q2, p), s = [a[0] + b[0], a[1] + b[1]];
      // the longest arrow stays inside the frame and short of the nearer fixed charge
      var r1 = Math.hypot(p[0] - Q1[0], p[1] - Q1[1]), r2 = Math.hypot(p[0] - Q2[0], p[1] - Q2[1]);
      var sc = Math.min(15, Math.min(MAXL, 0.6 * Math.min(r1, r2)) / Math.max(m.F1, m.F2, m.F));
      function tip(w) { return [p[0] + sc * w[0], p[1] + sc * w[1]]; }
      var t1 = tip(a), t2 = tip(b), tf = tip(s);
      // the distances (named when there is room), then the charges
      out.push(ln("ref", X(0), Y(0), X(p[0]), Y(p[1])), ln("ref", X(6), Y(0), X(p[0]), Y(p[1])));
      var n1 = [-(p[1]) / r1, p[0] / r1], n2 = [p[1] / r2, (6 - p[0]) / r2];   // outward normals, in units
      if (r1 * U > 75) out.push(tx("num it", X(0.3 * p[0]) + 11 * n1[0], Y(0.3 * p[1]) - 11 * n1[1] + 4,
        "r<tspan class=\"sub\" dy=\"3\">1</tspan>"));
      if (r2 * U > 75) out.push(tx("num it", X(6 + 0.3 * (p[0] - 6)) + 11 * n2[0], Y(0.3 * p[1]) - 11 * n2[1] + 4,
        "r<tspan class=\"sub\" dy=\"3\">2</tspan>"));
      out.push(charge(Q1, 9.6, 1), charge(Q2, 9.6, -1));
      out.push(tx("lab it", X(0), Y(0) + 25, "q<tspan class=\"sub\" dy=\"3\">1</tspan>"));
      out.push(tx("lab it", X(6), Y(0) + 25, "q<tspan class=\"sub\" dy=\"3\">2</tspan>"));
      out.push(charge(p, 6.6, 1));
      var lq = s[0] > 0 ? "end" : "start";
      out.push(tx("lab it", X(p[0]) + (s[0] > 0 ? -10 : 10), Y(p[1]) + 4, "q", lq));
      // the parallelogram, the copy of F2 from the tip of F1, the two forces and their sum
      out.push(ln("ref", X(t2[0]), Y(t2[1]), X(tf[0]), Y(tf[1])));
      out.push(arrow("alt", X(t1[0]), Y(t1[1]), X(tf[0]), Y(tf[1])));
      out.push(arrow("force", X(p[0]), Y(p[1]), X(t1[0]), Y(t1[1])));
      out.push(arrow("force", X(p[0]), Y(p[1]), X(t2[0]), Y(t2[1])));
      out.push(arrow("line", X(p[0]), Y(p[1]), X(tf[0]), Y(tf[1])));
      // when F lies close to the larger force, their labels go to opposite sides
      var big = m.F1 >= m.F2 ? a : b, cr = big[0] * s[1] - big[1] * s[0], dt = big[0] * s[0] + big[1] * s[1];
      var side = Math.abs(Math.atan2(cr, dt)) < 0.6 ? (cr > 0 ? -1 : 1) : 0;
      out.push(tag(X(p[0]), Y(p[1]), X(t1[0]), Y(t1[1]), vec("F", "1"), "lab a", m.F1 >= m.F2 ? -side : 0));
      out.push(tag(X(p[0]), Y(p[1]), X(t2[0]), Y(t2[1]), vec("F", "2"), "lab a", m.F1 >= m.F2 ? 0 : -side));
      out.push(tag(X(p[0]), Y(p[1]), X(tf[0]), Y(tf[1]), vec("F"), "lab", side));
      return out.join("");
    },
  };
})());
