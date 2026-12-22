/* A1, chapter 7, fig:str-random-walk. A random walk of N steps of one length l, each in a random direction in the
   plane, as a picture of a photon on its way out of the Sun, after the still program figs/A1/a1-07-random-walk.py
   (sec:str-interior, "The slow walk of light"). Each step has the length 1 (one l) and an angle drawn evenly from 0 to
   360 degrees. The angles come from a small fixed generator, mulberry32, started from the walk number, so a walk is
   the same in every browser and in the checks; the reader sets the number of steps N and the walk number, and so can
   try another walk. The still draws walk 31 of numpy's generator with seed 7, which this file does not repeat; the
   start walk, number 27, is one that ends, as the still's does, close to the circle: at N = 400 it ends 19.4 l from
   the start, 0.97 of sqrt(N) l.
   The left panel is the still: the path, the start (ink) and the end (accent), the dashed circle of radius sqrt(N) l,
   the typical distance after N steps (eq:str-random-walk), and the length of one step. The scale changes with N so
   that the circle and the whole path fit. The right panel gives the distance from the start against the step n for
   this walk, beside the curve sqrt(n) l and, dashed, the root mean square distance of the walks 1 to 1000 (the walks
   that the slider picks from), which the rule says is sqrt(n) l. Over these 1000 walks the mean of d^2/N at N = 400
   is 0.977, within the 3 percent of the still program.
   The model gives sqrt(N), the distance d of the end of this walk and d/sqrt(N), all in units of l, the root mean
   square distance of the 1000 walks over sqrt(N), and the path N l laid end to end. The third slider is the step of a
   photon in the Sun, l in millimetres: the photon needs N = (R_sun/l)^2 steps to get out, its path is R_sun^2/l, and
   at the speed of light it takes t = R_sun^2/(l c), with R_sun = 6.957e8 m, c = 299792458 m/s and the year of
   365.25 days. With the text's trial step l = 1 mm this is 1.6e12 s, or 51 000 years, which the text gives as
   50 000 years; a step of 0.30 mm gives the 170 000 years of a careful sum over the layers [@mitalas1992]. */
phbFigure("str-random-walk", (function () {
  var W = 600, H = 340;
  var CX = 152, CY = 186, RPX = 122;                 // the centre of the left panel and its half-size in px
  var PX0 = 372, PX1 = 580, PY0 = 66, PY1 = 286;     // the plot of the right panel
  var NMAX = 2000, WALKS = 1000;
  var RSUN = 6.957e8, C = 299792458, YEAR = 365.25 * 86400;
  var SUP = { "0": "⁰", "1": "¹", "2": "²", "3": "³", "4": "⁴", "5": "⁵", "6": "⁶", "7": "⁷", "8": "⁸", "9": "⁹", "-": "⁻" };

  // mulberry32: a small generator of 32 bits, numbers from 0 to 1
  function gen(a) {
    return function () {
      a = (a + 0x6D2B79F5) | 0;
      var t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }
  // the points of walk s after 0 to n steps
  function walk(s, n) {
    var r = gen(Math.imul(s, 0x9E3779B1) >>> 0), x = 0, y = 0, xs = [0], ys = [0];
    for (var i = 0; i < n; i++) {
      var a = 2 * Math.PI * r();
      x += Math.cos(a);
      y += Math.sin(a);
      xs.push(x);
      ys.push(y);
    }
    return [xs, ys];
  }
  // the mean square distance of the walks 1 to WALKS after 0 to NMAX steps, made once
  var MSQ = null;
  function msq() {
    if (MSQ) return MSQ;
    var sum = new Float64Array(NMAX + 1);
    for (var s = 1; s <= WALKS; s++) {
      var r = gen(Math.imul(s, 0x9E3779B1) >>> 0), x = 0, y = 0;
      for (var i = 1; i <= NMAX; i++) {
        var a = 2 * Math.PI * r();
        x += Math.cos(a);
        y += Math.sin(a);
        sum[i] += x * x + y * y;
      }
    }
    MSQ = Array.prototype.map.call(sum, function (q) { return q / WALKS; });
    return MSQ;
  }
  // a number a x 10^e with the figures given, with superscript digits, for the words of the readout
  function sci(x, figs, comma) {
    var e = Math.floor(Math.log10(x)), a = (x / Math.pow(10, e)).toFixed(figs - 1);
    if (Number(a) >= 10) { a = (1).toFixed(figs - 1); e += 1; }
    if (comma) a = a.replace(".", ",");
    return a + " × 10" + String(e).split("").map(function (c) { return SUP[c]; }).join("");
  }
  // a whole number with a space between the groups of three digits, as the text writes 50 000
  function grouped(x) { return String(Math.round(x)).replace(/\B(?=(\d{3})+(?!\d))/g, " "); }
  // x rounded to one significant figure
  function sig1(x) { var p = Math.pow(10, Math.floor(Math.log10(x))); return Math.round(x / p) * p; }
  // a step of 1, 2 or 5 times a power of ten, for about n ticks over the span
  function tickStep(span, n) {
    var raw = span / n, p = Math.pow(10, Math.floor(Math.log10(raw))), q = raw / p;
    return (q <= 1 ? 1 : q <= 2 ? 2 : q <= 5 ? 5 : 10) * p;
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
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function poly(c, pts, style) {
    return '<polyline class="' + c + '"' + (style ? ' style="' + style + '"' : "") + ' points="' + pts.join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var N = v.N, w = walk(v.seed, N), d = Math.hypot(w[0][N], w[1][N]), sq = Math.sqrt(N), q = msq()[N];
      var t = RSUN * RSUN / (v.l * 1e-3 * C), nsun = Math.pow(RSUN / (v.l * 1e-3), 2), ty = t / YEAR;
      return {
        sq: sq, d: d, ratio: d / sq, rmsr: Math.sqrt(q) / sq, msqr: q / N, path: N,
        say: d < sq ? "inside" : "outside",
        l: v.l, t: t, ty: ty, ty1: sig1(ty), nsun: nsun,
        t_en: sci(t, 2, false), t_vi: sci(t, 2, true), nsun_en: sci(nsun, 2, false), nsun_vi: sci(nsun, 2, true),
        ty_en: grouped(ty), ty_vi: grouped(ty),
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", N = v.N, w = walk(v.seed, N), xs = w[0], ys = w[1], i;
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];

      // the left panel: the path, the circle sqrt(N) l, the start and the end, to one scale that fits them all
      var far = 1.12 * m.sq;
      for (i = 0; i <= N; i++) far = Math.max(far, Math.abs(xs[i]), Math.abs(ys[i]));
      var s = RPX / far, pts = [];
      for (i = 0; i <= N; i++) pts.push(f(CX + s * xs[i]) + "," + f(CY - s * ys[i]));
      out.push(circ("ref", CX, CY, s * m.sq));
      out.push(poly("path", pts, "stroke-width:" + (N > 800 ? 0.8 : 1.1)));
      var ex = CX + s * xs[N], ey = CY - s * ys[N];
      out.push(circ("dot", CX, CY, 3.5), circ("dot-a", ex, ey, 4));
      // the word start on the side away from the end, and end below its dot (above it near the foot of the panel)
      var right = ex >= CX;
      out.push(tx("lab", CX + (right ? -6 : 6), CY - 7, vi ? "xuất phát" : "start", right ? "end" : "start"));
      out.push(tx("lab a", ex, ey + (ey > CY + RPX - 14 || (Math.abs(ex - CX) < 40 && ey < CY && ey > CY - 30) ? -9 : 17),
        vi ? "cuối" : "end"));
      // the label of the circle, outside it at 50 degrees
      var rc = s * m.sq, a50 = 50 * Math.PI / 180;
      out.push(tx("lab", CX + (rc + 6) * Math.cos(a50), CY - (rc + 6) * Math.sin(a50),
        "√" + it("N") + " " + it("ℓ") + " = " + t.num(m.sq, 1) + " " + it("ℓ"), "start"));
      out.push(tx("lab", CX, 24, it("N") + " = " + N + (vi ? " bước, bước ngẫu nhiên số " : " steps, walk ") + v.seed));
      // one step, to show its length
      var bx = CX - RPX + 4, by = CY + RPX + 14, bl = Math.max(s, 1.5);
      out.push(ln("line", bx, by, bx + bl, by), ln("tick", bx, by - 3, bx, by + 3), ln("tick", bx + bl, by - 3, bx + bl, by + 3));
      out.push(tx("lab", bx + bl + 5, by + 4, (vi ? "một bước " : "one step ") + it("ℓ"), "start"));

      // the right panel: the distance from the start against the step n
      var q = msq(), dist = [], top = m.sq * 1.1;
      for (i = 0; i <= N; i++) { dist.push(Math.hypot(xs[i], ys[i])); top = Math.max(top, dist[i], Math.sqrt(q[i])); }
      var ys_ = tickStep(top, 4), ymax = Math.ceil(top * 1.04 / ys_) * ys_, xs_ = tickStep(N, 4);
      function X(n) { return PX0 + (PX1 - PX0) * n / N; }
      function Y(d) { return PY1 - (PY1 - PY0) * d / ymax; }
      for (var g = 0; g <= ymax + 1e-9; g += ys_) {
        out.push(ln("grid", PX0, Y(g), PX1, Y(g)), tx("num", PX0 - 5, Y(g) + 3.5, t.num(g, 0), "end"));
      }
      for (g = 0; g <= N + 1e-9; g += xs_) {
        out.push(ln("tick", X(g), PY1, X(g), PY1 + 4), tx("num", X(g), PY1 + 15, t.num(g, 0)));
      }
      out.push(ln("axis", PX0, PY1, PX1, PY1), ln("axis", PX0, PY0, PX0, PY1));
      out.push(tx("num", (PX0 + PX1) / 2, PY1 + 30, vi ? "số bước " + it("n") : "step " + it("n")));
      out.push('<text class="num" transform="translate(' + f(PX0 - 30) + "," + f((PY0 + PY1) / 2) + ') rotate(-90)" ' +
        'text-anchor="middle">' + (vi ? "khoảng cách đến điểm xuất phát (" : "distance from the start (") + it("ℓ") +
        ")</text>");
      var every = Math.max(1, Math.floor(N / 400)), pr = [], ps = [], pw = [];
      for (i = 0; i <= N; i += every) {
        pr.push(f(X(i)) + "," + f(Y(Math.sqrt(q[i]))));
        ps.push(f(X(i)) + "," + f(Y(Math.sqrt(i))));
      }
      for (i = 0; i <= N; i++) pw.push(f(X(i)) + "," + f(Y(dist[i])));
      out.push(poly("line", ps, "stroke-width:1.2"), poly("alt", pr), poly("path", pw, "stroke-width:1.3"));
      out.push(circ("dot-a", X(N), Y(m.d), 3.5));
      // the key, above the plot
      var KX = PX0 - 32;
      out.push(ln("path", KX, 15, KX + 18, 15), tx("lab", KX + 24, 19, vi ? "bước ngẫu nhiên này" : "this walk", "start"));
      out.push(ln("line", KX, 32, KX + 18, 32), tx("lab", KX + 24, 36, "√" + it("n") + " " + it("ℓ"), "start"));
      out.push(ln("alt", KX, 49, KX + 18, 49), tx("lab", KX + 24, 53, vi ? "căn quân phương của " + WALKS +
        " bước ngẫu nhiên" : "root mean square of walks 1 to " + WALKS, "start"));
      return out.join("");
    },
  };
})());
