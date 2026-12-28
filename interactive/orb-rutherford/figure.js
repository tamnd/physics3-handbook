/* M3, chapter 5, fig:orb-coulomb. An alpha particle (4.002602 u) passes a gold nucleus (196.966570 u, Z = 79) at
   rest. In the frame of the centre of mass the relative motion has the energy E = K M/(M + m), with K the kinetic
   energy of the alpha in the lab, and the force constant is k = 2 x 79 x 1.43996448 MeV fm. The distance of the
   head-on approach is d = k/E, the scattering angle is tan(Theta/2) = d/(2b) and the nearest distance is
   r_min = (d/2)(1 + 1/sin(Theta/2)). The path of the relative coordinate is the branch of a hyperbola with the
   nucleus at its far focus: semi-axes a = d/2 and b, the centre at (-d/2, b), the near point in the direction
   (180 + Theta)/2 degrees. Left, the path in a box 160 fm across (wider when d is over 45 fm, so that the turn
   stays in it, with a scale bar), with the incoming line (dashed), the outgoing asymptote and the circle of radius
   r_min. Right, a fixed beam of 2000 alphas spread evenly over a disc of
   radius 100 fm (b = 100 sqrt(x), x from a seeded generator) and the count of their Theta in bins of 15 degrees on a
   logarithmic axis, with the Rutherford count 2000 (b(lo)^2 - b(hi)^2)/100^2 of each bin as a mark, where
   b(Theta) = (d/2) cot(Theta/2), at most 100 fm. */
phbFigure("orb-rutherford", (function () {
  var RAD = Math.PI / 180, MA = 4.002602, MG = 196.966570, KC = 2 * 79 * 1.43996448, BMAX = 100, NB = 2000;
  var BIN = 15, NBIN = 12;
  var W = 360, H = 200;
  var FX0 = -90, FX1 = 70, FY0 = -30, FY1 = 110, S = 170 / 160, BX0 = 8, BY1 = 163;   // the box of the path
  var HX0 = 214, HX1 = 350, HY0 = 18, HY1 = 166, LMIN = Math.log(0.6), LMAX = Math.log(2000);
  var beam = (function () {           // mulberry32, seed 1
    var seed = 1, out = new Float64Array(NB), k;
    function next() {
      seed = (seed + 0x6D2B79F5) | 0;
      var x = Math.imul(seed ^ (seed >>> 15), 1 | seed);
      x = (x + Math.imul(x ^ (x >>> 7), 61 | x)) ^ x;
      return ((x ^ (x >>> 14)) >>> 0) / 4294967296;
    }
    for (k = 0; k < NB; k++) out[k] = BMAX * Math.sqrt(next());
    return out;
  })();
  var ZF = 1;                         // the box is ZF times 160 fm across (draw sets it)
  var BX1 = BX0 + (FX1 - FX0) * S, BY0 = BY1 - (FY1 - FY0) * S;
  function PX(x) { return BX0 + (x - FX0 * ZF) * S / ZF; }
  function PY(y) { return BY1 - (y - FY0 * ZF) * S / ZF; }
  function HX(th) { return HX0 + (HX1 - HX0) * th / 180; }
  function HY(n) { return HY1 - (HY1 - HY0) * (Math.log(n) - LMIN) / (LMAX - LMIN); }
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  // the part of the segment a-b inside the box, as [x1, y1, x2, y2, t1, t2], or null (Liang and Barsky)
  function cut(ax, ay, bx, by, bx0, by0, bx1, by1) {
    var t0 = 0, t1 = 1, dx = bx - ax, dy = by - ay, i, r;
    var p = [-dx, dx, -dy, dy], q = [ax - bx0, bx1 - ax, ay - by0, by1 - ay];
    for (i = 0; i < 4; i++) {
      if (p[i] === 0) { if (q[i] < 0) return null; continue; }
      r = q[i] / p[i];
      if (p[i] < 0) { if (r > t1) return null; if (r > t0) t0 = r; }
      else { if (r < t0) return null; if (r < t1) t1 = r; }
    }
    return [ax + t0 * dx, ay + t0 * dy, ax + t1 * dx, ay + t1 * dy, t0, t1];
  }
  // a polyline of the class c through the points (in fm), cut to the box: one polyline for each run inside it
  function clipped(c, pts) {
    var out = [], run = [], k, s, box = [BX0, BY0, BX1, BY1];
    function flush() {
      if (run.length > 1) out.push('<polyline class="' + c + '" points="' + run.join(" ") + '"/>');
      run = [];
    }
    for (k = 1; k < pts.length; k++) {
      s = cut(PX(pts[k - 1][0]), PY(pts[k - 1][1]), PX(pts[k][0]), PY(pts[k][1]), box[0], box[1], box[2], box[3]);
      if (!s) { flush(); continue; }
      if (s[4] > 0) flush();
      if (!run.length) run.push(f(s[0]) + "," + f(s[1]));
      run.push(f(s[2]) + "," + f(s[3]));
      if (s[5] < 1) flush();
    }
    flush();
    return out.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var E = v.K * MG / (MG + MA), d = KC / E, th = 2 * Math.atan(d / (2 * v.b));
      var rmin = 0.5 * d * (1 + 1 / Math.sin(th / 2)), counts = [], want = [], back = 0, k, j;
      for (j = 0; j < NBIN; j++) counts.push(0);
      for (k = 0; k < NB; k++) {
        var tk = 2 * Math.atan(d / (2 * beam[k])) / RAD;
        counts[Math.min(NBIN - 1, Math.floor(tk / BIN))]++;
        if (tk > 90) back++;
      }
      function bof(deg) { return deg <= 0 ? BMAX : Math.min(BMAX, 0.5 * d / Math.tan(deg * RAD / 2)); }
      for (j = 0; j < NBIN; j++) {
        var b1 = bof(j * BIN), b2 = j === NBIN - 1 ? 0 : bof((j + 1) * BIN);
        want.push(NB * (b1 * b1 - b2 * b2) / (BMAX * BMAX));
      }
      var backx = NB * Math.pow(Math.min(BMAX, 0.5 * d), 2) / (BMAX * BMAX);
      return {
        E: E, d: d, Theta: th / RAD, rmin: rmin, back: back, backx: Math.round(backx), counts: counts, want: want,
        say: th / RAD > 90 ? "back" : th / RAD >= 10 ? "side" : "slight",
      };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, j;
      var th = m.Theta * RAD, a = m.d / 2, b = v.b, ecc = 1 / Math.sin(th / 2), ph0 = (Math.PI + th) / 2;
      var c0 = Math.cos(ph0), s0 = Math.sin(ph0), cx = -a, cy = b, big = 400;
      ZF = Math.max(1, m.d / 45);
      out.push('<rect class="grid" x="' + f(BX0) + '" y="' + f(BY0) + '" width="' + f(BX1 - BX0) + '" height="' +
        f(BY1 - BY0) + '"/>');
      // the incoming line, the outgoing asymptote, the circle of r_min
      out.push(clipped("ref", [[FX0 * ZF - 10, b], [FX1 * ZF + 10, b]]));
      out.push(clipped("ref", [[cx, cy], [cx + big * Math.cos(th), cy + big * Math.sin(th)]]));
      var ring = [];
      for (k = 0; k <= 240; k++) {
        ring.push([m.rmin * Math.cos(k * Math.PI / 120), m.rmin * Math.sin(k * Math.PI / 120)]);
      }
      out.push(clipped("ref", ring));
      // the path: x' = a e + a cosh u, y' = b sinh u about the near-point direction, from far out to far out
      var path = [], top = Math.acosh(Math.max(2, 1000 / a)), xp, yp;
      for (k = -400; k <= 400; k++) {
        var uu = top * k / 400;
        xp = a * ecc + a * Math.cosh(uu); yp = b * Math.sinh(uu);
        path.push([xp * c0 - yp * s0, xp * s0 + yp * c0]);
      }
      out.push(clipped("path", path));
      out.push(circ("dot", PX(0), PY(0), 3.4));
      // the angle Theta at the centre of the hyperbola, between the two dashed lines
      var ra = 13, n = Math.max(2, Math.ceil(m.Theta / 6)), arc = [];
      for (k = 0; k <= n; k++) {
        var q = th * k / n;
        arc.push(f(PX(cx) + ra * Math.cos(q)) + "," + f(PY(cy) - ra * Math.sin(q)));
      }
      out.push('<polyline class="tick" points="' + arc.join(" ") + '"/>');
      // the name on the bisector, or past the end of the arc when the angle is too narrow to hold it
      var qa = m.Theta >= 40 ? th / 2 : th + 30 * RAD, rl = m.Theta >= 40 ? 25 : 19;
      out.push(tx("num", PX(cx) + rl * Math.cos(qa), PY(cy) - rl * Math.sin(qa) + 3.5, it("Θ")));
      // the scale bar in the lower half, where the path never goes; the values under the box
      var bar = 100 * S / ZF <= 60 ? 100 : 50 * S / ZF <= 60 ? 50 : 20, bl = bar * S / ZF;
      out.push(ln("axis", BX0 + 6, BY1 - 8, BX0 + 6 + bl, BY1 - 8));
      out.push(ln("tick", BX0 + 6, BY1 - 11, BX0 + 6, BY1 - 5));
      out.push(ln("tick", BX0 + 6 + bl, BY1 - 11, BX0 + 6 + bl, BY1 - 5));
      out.push(tx("lab", BX0 + 6 + bl / 2, BY1 - 13, bar + " fm"));
      out.push(tx("num", BX0, BY1 + 15, it("b") + " = " + t.num(b, 1) + " fm, " + it("K") + " = " + t.num(v.K, 1) +
        " MeV", "start"));
      out.push(tx("num", BX0, BY1 + 29, it("Θ") + " = " + t.num(m.Theta, 1) + "°, " + it("r") + sub("min") + " = " +
        t.num(m.rmin, 1) + " fm", "start"));
      // the counter: grid, ticks, titles, the bars and the Rutherford marks
      for (k = 1; k <= 1000; k *= 10) {
        out.push(ln("grid", HX0, HY(k), HX1, HY(k)));
        out.push(tx("num", HX0 - 4, HY(k) + 3.5, t.num(k, 0), "end"));
      }
      for (k = 0; k <= 180; k += 45) {
        out.push(ln("tick", HX(k), HY1, HX(k), HY1 + 4));
        out.push(tx("num", HX(k), HY1 + 14, t.num(k, 0)));
      }
      for (j = 0; j < 12; j++) {
        var x1 = HX(j * BIN) + 1, x2 = HX((j + 1) * BIN) - 1;
        if (m.counts[j] > 0) {
          var yt = HY(m.counts[j]);
          out.push('<rect class="soft" x="' + f(x1) + '" y="' + f(yt) + '" width="' + f(x2 - x1) + '" height="' +
            f(HY1 - yt) + '"/>');
        }
        if (m.want[j] >= 0.6) out.push(ln("line", x1 - 0.5, HY(m.want[j]), x2 + 0.5, HY(m.want[j])));
      }
      out.push(ln("ref", HX(90), HY0, HX(90), HY1));
      out.push(ln("axis", HX0, HY1, HX1, HY1), ln("axis", HX0, HY1, HX0, HY0 - 8));
      out.push(tx("num", HX0 - 24, HY0 - 10, it("N"), "start"));
      out.push(tx("num", HX1, HY1 + 27, it("Θ") + " (°)", "end"));
      out.push(tx("num", HX1 - 2, HY0 + 2, "Θ > 90°: " + t.num(m.back, 0), "end"));
      out.push(circ("dot-a", HX(m.Theta), HY1, 3.2));
      return out.join("");
    },
  };
})());
