/* M2, chapter 3, fig:rsn-walkers. The phases of the sideways pushes of 40 walkers of a crowd as dots on a circle,
   after the idea of the model of Strogatz and coworkers. The arrow is the mean of the unit vectors to the dots; its
   length R is 1 when all push in step. As in the still picture, the numbers only show the idea; this is not a
   solution of the model. (a), grey: the 40 random phases of the still picture, figs/M2/m2-03-walkers.py (numpy seed
   2026), R = 0.21, a crowd on a still deck. (b), live: a crowd of N walkers, of which the dots are 40. Each walker i
   has its own free phase a_i, the phase of (a), and an offset d_i from the phase of the deck (60 degrees) when it is
   pulled into step, the offset of panel (b) of the still picture. The pull grows with the sway, and the sway with the
   crowd: below the critical crowd N_C = 165 there is no sway and no walker is pulled; above it the offsets shrink as
   1/sqrt(N (N - N_C)), the form of the pull K R in the Kuramoto model of such a crowd, scaled to be the offsets of the
   still picture at N = 200. A walker whose offset would pass half a cycle is not held and keeps its free phase.
   So at the start value N = 200 the live panel is panel (b) of the still picture, R = 0.79. The graph below gives R
   of the 40 walkers against N, in grey, with the live value as a dot. */
phbFigure("rsn-walkers", (function () {
  var FREE = [1.124281, 4.020693, 2.935934, 2.327923, 2.230011, 4.966973, 5.687186, 1.114343, 4.101568, 1.874292,
    6.075603, 5.779589, 3.995294, 4.729555, 3.236806, 5.189253, 2.817258, 2.128821, 1.746092, 1.422093, 3.303805,
    2.707500, 4.166887, 0.080679, 2.812994, 2.294499, 1.227719, 3.737653, 2.735153, 1.884902, 1.315800, 5.495425,
    5.010604, 3.812069, 2.168331, 5.949044, 3.539804, 2.719128, 5.657692, 2.006484];
  var PULLED = [1.351120, 1.573228, 1.169850, 0.670405, 0.551708, 1.913788, 1.403565, 1.479034, 2.357290, 0.557680,
    2.582872, 2.937742, 2.018245, 1.543461, 0.648904, 1.643889, 0.781582, 1.034207, 0.872938, 1.217496, 1.820044,
    0.713847, 0.455955, 0.445424, 0.466231, 0.188536, 0.499437, 1.823157, 0.691210, 1.201462, 0.317061, 1.148988,
    0.002729, 0.627944, 2.399921, 0.697416, 1.719183, 1.320230, 0.955406, 0.655933];
  var DECK = Math.PI / 3, NC = 165, NS = 200, NMIN = 40, NMAX = 400;
  var W = 340, H = 262, CR = 44, CY = 62, CA = 85, CB = 255, GX0 = 36, GX1 = 326, GT = 160, GB = 228;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function dot(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  // the class of an arrow head: the classes of thin lines have no fill, so their heads take the ink or the accent
  function headClass(c) {
    if (/vel|force|fill/.test(c)) return c + " head";
    return (/path/.test(c) ? "fill-a" : "fill-ink") + " head";
  }
  function arrow(c, x1, y1, x2, y2) {
    var L = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / L, uy = (y2 - y1) / L, h = 6;
    if (L < h + 1) return dot(c === "force" ? "dot-a" : "muted", x2, y2, 1.6);
    var bx = x2 - h * ux, by = y2 - h * uy;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + headClass(c) + '" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - 2.8 * uy) + "," + f(by + 2.8 * ux) + " " + f(bx + 2.8 * uy) + "," + f(by - 2.8 * ux) + '"/>';
  }
  // the phases of the 40 walkers in a crowd of n, and which of them are pulled into step
  function phases(n) {
    var s = n > NC ? Math.sqrt(NS * (NS - NC)) / Math.sqrt(n * (n - NC)) : Infinity;
    return FREE.map(function (a, i) {
      var off = (PULLED[i] - DECK) * s;
      return Math.abs(off) <= Math.PI ? { th: DECK + off, held: true } : { th: a, held: false };
    });
  }
  function mean(ps) {
    var c = 0, s = 0;
    ps.forEach(function (p) { c += Math.cos(p.th); s += Math.sin(p.th); });
    return [c / ps.length, s / ps.length];
  }
  function circle(cx, ps, live) {
    var out = ['<circle class="muted" cx="' + cx + '" cy="' + CY + '" r="' + CR + '"/>'], mv = mean(ps);
    ps.forEach(function (p) {
      out.push(dot(live ? (p.held ? "dot-a" : "dot") : "muted", cx + CR * Math.cos(p.th), CY - CR * Math.sin(p.th),
        live ? 2.1 : 1.9));
    });
    out.push(dot(live ? "dot" : "muted", cx, CY, 1.4));
    out.push(arrow(live ? "force" : "muted", cx, CY, cx + CR * mv[0], CY - CR * mv[1]));
    return out.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var ps = phases(v.N), mv = mean(ps), R = Math.hypot(mv[0], mv[1]);
      var held = ps.filter(function (p) { return p.held; }).length;
      return { R: R, held: held, push: v.N * R, Nc: NC, say: v.N > NC ? "step" : "still" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, vi = t.lang === "vi";
      var Rit = '<tspan class="it">R</tspan> = ';
      // (a) grey, the crowd on a still deck; (b) live, the crowd of N walkers
      var free = FREE.map(function (a) { return { th: a, held: false }; }), ra = mean(free);
      out.push(circle(CA, free, false), circle(CB, phases(v.N), true));
      out.push(tx("num", CA, CY + CR + 17, (vi ? "(a) đám đông nhỏ: " : "(a) a small crowd: ") + Rit +
        t.num(Math.hypot(ra[0], ra[1]), 2)));
      out.push(tx("lab a", CB, CY + CR + 17, "(b) " + v.N + (vi ? " người đi bộ: " : " walkers: ") + Rit +
        t.num(m.R, 2)));
      // the graph of R of the 40 walkers against N
      function X(n) { return GX0 + (GX1 - GX0) * (n - NMIN) / (NMAX - NMIN); }
      function Y(r) { return GB - (GB - GT) * r; }
      [100, 200, 300, 400].forEach(function (n) {
        out.push(ln("grid", X(n), Y(0), X(n), Y(1)), tx("num", X(n), GB + 13, String(n)));
      });
      out.push(tx("num", X(NMIN), GB + 13, String(NMIN)));
      [0.5, 1].forEach(function (r) { out.push(ln("grid", X(NMIN), Y(r), X(NMAX), Y(r))); });
      [0, 0.5, 1].forEach(function (r) { out.push(tx("num", GX0 - 4, Y(r) + 3.5, t.num(r, r === 0.5 ? 1 : 0), "end")); });
      out.push(ln("axis", X(NMIN), Y(0), X(NMAX), Y(0)), ln("axis", X(NMIN), Y(0), X(NMIN), Y(1.05)));
      out.push(tx("lab", GX0 + 4, GT - 6, '<tspan class="it">R</tspan>', "start"));
      out.push(tx("lab", W - 4, H - 4, '<tspan class="it">N</tspan>', "end"));
      out.push(ln("ref", X(NC), Y(0), X(NC), Y(1)));
      out.push(tx("num", X(NC) - 3, Y(0.88), '<tspan class="it">N</tspan><tspan class="sub it" dy="3">C</tspan>' +
        '<tspan dy="-3"> = ' + NC + "</tspan>", "end"));
      var pts = [];
      for (k = NMIN; k <= NMAX; k += 5) {
        var mv = mean(phases(k));
        pts.push(f(X(k)) + "," + f(Y(Math.hypot(mv[0], mv[1]))));
      }
      out.push('<polyline class="muted" points="' + pts.join(" ") + '"/>');
      out.push(dot("dot-a", X(v.N), Y(m.R), 3.4));
      return out.join("");
    },
  };
})());
