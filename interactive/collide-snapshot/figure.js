/* M1, chapter 7, fig:collide-snapshot. 30 equal smooth hard discs (mass 1) of radius 0.04 in a square box of side 1
   whose edges wrap around, all with the speed 1 at the start, as collide_discs() of figs/M1/_m1_07.py with the seed 6:
   X0 and V0 are its start, copied from it. The model is the same event-driven simulation, one collision at a time:
   the time of the next collision of each pair from |dr + dv t| = 2 radius for the nearest image and its eight
   neighbours; all discs move to the first collision, and that pair changes the component of its relative velocity
   along the line of the centres by the factor -e. The reader sets the number of collisions and e. Left, the box, with
   the velocity arrows of 0.1 of the side for the speed 1 (a disc or an arrow that crosses an edge is also drawn where
   it comes back in); right, the speeds of the discs, sorted. At 0 collisions it is panel (a) of the still picture. */
phbFigure("collide-snapshot", (function () {
  var X0 = [[0.5381643514719432, 0.34327086981333843], [0.36906723979537825, 0.37449676558788236], [0.9874449901864666, 0.6327562726071461], [0.6743239305044936, 0.32996345538545835], [0.6799176611640223, 0.12297237488719004], [0.051729231983775215, 0.850191346808787], [0.008895805535434675, 0.9787675621852967], [0.8270030258190536, 0.7852109593263714], [0.0480834870025465, 0.20743926620697473], [0.8498656310952118, 0.4324948116550308], [0.18633631867782952, 0.49726791274147364], [0.7594665768223351, 0.5398572043444361], [0.4180541658838901, 0.8869644908266218], [0.45413570158612715, 0.5392471125052046], [0.9704891521408106, 0.2759831364335955], [0.31204101740933243, 0.881289194448939], [0.82776761842672, 0.8947148411005522], [0.15066412940852458, 0.2519549749279588], [0.8413605920364834, 0.09180912362916327], [0.27427056831837293, 0.45176270667600604], [0.8686842625607631, 0.631263353518896], [0.6540000792558182, 0.592221568410907], [0.31362452768481364, 0.7813993248141204], [0.8275204226482884, 0.9937963090206281], [0.7243256772803937, 0.8081795029301824], [0.1549332778365866, 0.9569553704532238], [0.08474372520422124, 0.7322297512560869], [0.8164061459176929, 0.19972853619479902], [0.9537573481647486, 0.39973267183823813], [0.285312833471564, 0.6932960943731498]];
  var V0 = [[-0.9699802284974964, 0.24318379124428616], [0.7072265834131564, 0.7069869586588947], [-0.8534747551446434, -0.5211341884109993], [0.9788072455985681, -0.20478372973394224], [0.3978944866507922, 0.9174311840639071], [0.9724791668929701, -0.23298984947665594], [0.7372143212037127, 0.6756589706443252], [-0.8868986641016716, -0.4619640241562868], [0.46193703370724604, 0.8869127222504763], [0.99967977817136, -0.025304962265542602], [-0.9514648185974527, -0.3077575327612901], [0.6923937694127185, -0.7215198320756314], [-0.26385158400314396, -0.9645632906238096], [-0.9482258319416661, 0.31759686969259515], [-0.06035967382747448, 0.9981766926628977], [0.6941260262263572, -0.7198534987865284], [0.7512502112236389, -0.6600175150224711], [0.21221248603208565, -0.9772235469799537], [0.349749231475298, -0.9368433567477747], [0.9658112882090212, 0.25924612932121266], [0.19340874318993667, 0.9811182691488775], [-0.941859505735031, -0.3360069515003569], [0.8806240474980734, 0.47381566771067296], [-0.8434909671214369, -0.5371433592482951], [0.9455857106291868, -0.32537311482956893], [-0.6068921742795726, 0.7947841774961381], [-0.36592757971611795, -0.9306433293174696], [0.29766269344840246, 0.9546711061559591], [0.2878600102121261, -0.9576724985717584], [0.7956756395852518, -0.6057229371342978]];
  var N = 30, RAD = 0.04, SIG = 0.08, W = 360, H = 226, BX = 10, BY = 8, BS = 196, K = 0.1;
  var cache = {};

  // the round of numpy: halves go to the even neighbour
  function rint(x) {
    var r = Math.round(x);
    if (Math.abs(x % 1) === 0.5) r = 2 * Math.round(x / 2);
    return r;
  }
  // the hypot of Python, correctly rounded: the sum of the squares to twice the precision, then one Newton step for
  // its square root (Math.hypot of JavaScript is off in the last bit in about a third of the cases)
  function split(a) { var c = 134217729 * a, h = c - (c - a); return [h, a - h]; }
  function prod(a, b) {
    var p = a * b, x = split(a), y = split(b);
    return [p, ((x[0] * y[0] - p) + x[0] * y[1] + x[1] * y[0]) + x[1] * y[1]];
  }
  function hypot(a, b) {
    var p = prod(a, a), q = prod(b, b), s = p[0] + q[0], bb = s - p[0], lo = ((p[0] - (s - bb)) + (q[0] - bb)) + p[1] + q[1];
    var h = Math.sqrt(s + lo), hh = prod(h, h);
    return h + (((s - hh[0]) - hh[1]) + lo) / (2 * h);
  }
  function mod1(a) { var r = a % 1; if (r !== 0 && r < 0) r += 1; return r; }
  function run(e, ncoll) {
    var x = X0.map(function (p) { return p.slice(); }), v = V0.map(function (p) { return p.slice(); });
    var t = 0, i, j, s, sx, sy;
    for (var c = 0; c < ncoll; c++) {
      var best = Infinity, bi = -1, bj = -1;
      for (i = 0; i < N; i++) {
        for (j = i + 1; j < N; j++) {
          var drx = x[j][0] - x[i][0], dry = x[j][1] - x[i][1];
          drx -= rint(drx); dry -= rint(dry);
          var dvx = v[j][0] - v[i][0], dvy = v[j][1] - v[i][1], vv = dvx * dvx + dvy * dvy, first = Infinity;
          for (sx = -1; sx <= 1; sx++) {
            for (sy = -1; sy <= 1; sy++) {
              var rx = drx + sx, ry = dry + sy, b = rx * dvx + ry * dvy;
              var disc = b * b - vv * ((rx * rx + ry * ry) - SIG * SIG);
              if (b < 0 && disc > 0) first = Math.min(first, Math.max((-b - Math.sqrt(disc)) / vv, 0));
            }
          }
          if (first < best) { best = first; bi = i; bj = j; }
        }
      }
      for (i = 0; i < N; i++) { x[i][0] = mod1(x[i][0] + v[i][0] * best); x[i][1] = mod1(x[i][1] + v[i][1] * best); }
      t += best;
      var r0 = x[bj][0] - x[bi][0], r1 = x[bj][1] - x[bi][1];
      r0 -= rint(r0); r1 -= rint(r1);
      var n = hypot(r0, r1), u0 = r0 / n, u1 = r1 / n;
      var g = 0.5 * (1 + e) * ((v[bj][0] - v[bi][0]) * u0 + (v[bj][1] - v[bi][1]) * u1);
      v[bi][0] += g * u0; v[bi][1] += g * u1; v[bj][0] -= g * u0; v[bj][1] -= g * u1;
    }
    return { x: x, v: v, t: t };
  }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  function arrow(c, x1, y1, x2, y2) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1)), ux = (x2 - x1) / n, uy = (y2 - y1) / n;
    var h = Math.min(5, n), w = 2.6, bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var key = v.e + "/" + v.n;
      if (!cache[key]) cache[key] = run(v.e, v.n);
      var r = cache[key], sp = r.v.map(function (u) { return hypot(u[0], u[1]); });
      var k = 0, px = 0, py = 0;
      r.v.forEach(function (u) { k += 0.5 * (u[0] * u[0] + u[1] * u[1]); px += u[0]; py += u[1]; });
      return { n: v.n, x: r.x, v: r.v, t: r.t, sp: sp, vmax: Math.max.apply(null, sp), vmin: Math.min.apply(null, sp),
        kr: k / 15, px: px, py: py, say: v.n === 0 ? "start" : v.e === 1 ? "elastic" : "cools" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi";
      // the box, with the discs and their copies that show in it, clipped at its edges
      out.push('<defs><clipPath id="cs-box"><rect x="' + BX + '" y="' + BY + '" width="' + BS + '" height="' + BS +
        '"/></clipPath></defs><g clip-path="url(#cs-box)">');
      var shapes = [];
      m.x.forEach(function (p, i) {
        var u = m.v[i];
        for (var sx = -1; sx <= 1; sx++) {
          for (var sy = -1; sy <= 1; sy++) {
            var a = [p[0] + sx, p[1] + sy], b = [a[0] + K * u[0], a[1] + K * u[1]];
            if (Math.min(a[0] - RAD, b[0]) < 1 && Math.max(a[0] + RAD, b[0]) > 0 && Math.min(a[1] - RAD, b[1]) < 1 &&
                Math.max(a[1] + RAD, b[1]) > 0) shapes.push([a, b]);
          }
        }
      });
      function P(q) { return [BX + BS * q[0], BY + BS * (1 - q[1])]; }
      shapes.forEach(function (s) { var a = P(s[0]); out.push(circ("ground", a[0], a[1], BS * RAD)); });
      shapes.forEach(function (s) {
        var a = P(s[0]), b = P(s[1]);
        if (Math.hypot(b[0] - a[0], b[1] - a[1]) > BS * RAD + 3) out.push(arrow("force", a[0], a[1], b[0], b[1]));
      });
      out.push("</g>", '<rect class="line" x="' + BX + '" y="' + BY + '" width="' + BS + '" height="' + BS + '"/>');
      // the speeds, sorted, as bars, with the start speed dashed
      var L = 250, R = 350, T = 28, B = BY + BS, VM = 3;
      function Y(s) { return B - (B - T) * s / VM; }
      var sp = m.sp.slice().sort(function (a, b) { return a - b; }), bw = (R - L) / N;
      sp.forEach(function (s, i) {
        out.push('<rect class="fill-a" x="' + f(L + i * bw + 0.4) + '" y="' + f(Y(Math.min(s, VM))) + '" width="' +
          f(bw - 0.8) + '" height="' + f(B - Y(Math.min(s, VM))) + '"/>');
      });
      out.push(ln("axis", L, B, R, B), ln("axis", L, B, L, T - 4), ln("ref", L, Y(1), R, Y(1)));
      for (var s = 0; s <= 3; s++) out.push(ln("tick", L - 3, Y(s), L, Y(s)), tx("num", L - 5, Y(s) + 3.5, String(s), "end"));
      out.push(tx("lab", L + 6, 14, '<tspan class="it">v</tspan>/<tspan class="it">v</tspan><tspan class="sub" dy="3">0</tspan>', "start"));
      out.push(tx("num", (L + R) / 2, B + 14, vi ? "các đĩa, theo tốc độ" : "the discs, by speed"));
      return out.join("");
    },
  };
})());
