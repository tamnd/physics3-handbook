/* S14, chapter 12, fig:spr-series-parallel (sec:spr-two-springs, ex:spr-two). Two equal light springs of
   K = 200 N/m (TW_K of figs/S14/_s14_12a.py) carry a load F, below their limits of proportionality. In series each
   spring carries the whole load and stretches F/K, and the stretches add (eq:spr-series); in parallel, joined by a
   light bar with the load at its middle, each spring carries F/2 and both stretch F/(2K) (eq:spr-parallel). The
   reader chooses series or parallel and sets the load. As the still figs/S14/s14-12-series-parallel.py: three panels
   to one scale (S px for each metre, each spring 0.10 m long with no load, a drawing choice of the still), (a) one
   spring, (b) two in series, (c) two in parallel, all under the same load, with a dashed line at the bottom of each
   set with no load and a dimension arrow for its extension. The panel that the reader chooses has a tinted ground,
   and its name is in the accent colour. In the series panel, short dashed lines and arrows on the left mark the
   stretch of each spring. Under each panel, the spring constant of the set. */
phbFigure("spr-series-parallel", (function () {
  var K = 200, N0 = 0.10, FMAX = 20;
  var W = 520, H = 310;
  var S = 500, TOP = 34, CW = 13, BW = 40, BH = 18, CORD = 7;      // px for each metre, the ceiling, coil width, block
  var PX = [78, 250, 424], PG = 17, BAR = 26;                      // the middles of the panels; parallel springs at +-PG
  var NAMES = {
    one: ["(a) one spring", "(a) một lò xo"],
    ser: ["(b) in series", "(b) mắc nối tiếp"],
    par: ["(c) in parallel", "(c) mắc song song"]
  };
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function pl(c, ps, extra) {
    return '<polyline class="' + c + '" points="' + ps.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") +
      '"' + (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function rect(c, x, y, w, h, extra) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"' +
      (extra || "") + "/>";
  }
  var THIN = ' style="stroke-width:0.7"';
  // a ceiling from x0 to x1 at y, hatched above, as ph.ceiling
  function ceiling(out, x0, x1, y) {
    out.push(ln("line", x0, y, x1, y, ' style="stroke-width:1.3"'));
    for (var x = x0 + 4; x <= x1 + 0.1; x += 9) out.push(ln("muted", x, y, x - 6, y - 8, THIN));
  }
  // a spring from (x, y1) down to (x, y2), as ph.spring: straight ends of `lead` px (at most a fifth of the
  // length) and a zigzag of `coils` turns between them
  function spring(out, x, y1, y2, coils) {
    var L = y2 - y1, lead = Math.min(4, L / 5), body = L - 2 * lead, m = 2 * coils, ps = [[x, y1], [x, y1 + lead]], i;
    for (i = 0; i < m; i++) ps.push([x + (i % 2 === 0 ? 1 : -1) * CW / 2, y1 + lead + (i + 0.5) * body / m]);
    ps.push([x, y2 - lead], [x, y2]);
    out.push(pl("line", ps, ' style="stroke-width:1.1"'));
  }
  // the load: a short cord from (x, y) down to a block with its weight in it
  function load(out, x, y, s) {
    out.push(ln("line", x, y, x, y + CORD, ' style="stroke-width:1"'));
    out.push(rect("ground", x - BW / 2, y + CORD, BW, BH), tx("num", x, y + CORD + BH / 2 + 3.5, s));
  }
  // a dimension arrow at x from y1 down to y2 (a double arrow; just a tick when it is too short for heads)
  function dim(out, x, y1, y2) {
    var L = y2 - y1, h = Math.min(5, L / 2.2);
    out.push(ln("tick", x - 3, y1, x + 3, y1, THIN), ln("tick", x - 3, y2, x + 3, y2, THIN));
    if (L < 1) return;
    out.push(ln("ref", x, y1, x, y2, ' style="stroke-dasharray:none;stroke-width:0.8"'));
    if (L >= 6) {
      out.push('<polygon class="fill-ink" points="' + f(x) + "," + f(y1) + " " + f(x - 2.4) + "," + f(y1 + h) + " " +
        f(x + 2.4) + "," + f(y1 + h) + '"/>');
      out.push('<polygon class="fill-ink" points="' + f(x) + "," + f(y2) + " " + f(x - 2.4) + "," + f(y2 - h) + " " +
        f(x + 2.4) + "," + f(y2 - h) + '"/>');
    }
  }
  function dashed(out, x0, x1, y) { out.push(ln("ref", x0, y, x1, y)); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var par = Math.round(v.arr) === 1, F = v.F;
      var serK = 1 / (1 / K + 1 / K), parK = K + K;
      var F1 = par ? F / 2 : F, x1 = F1 / K, x = par ? x1 : x1 + x1;
      return { arr: par ? 1 : 0, F: F, k1: K, F1: F1, x1: x1, x: x, kp: par ? parK : serK, kser: serK, kpar: parK,
        xone: F / K, xser: F / K + F / K, xpar: F / 2 / K,
        say: F === 0 ? "none" : par ? "parallel" : "series" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? 1 : 0, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var sel = m.arr === 1 ? 2 : 1, F = m.F, s = t.num(F, 0) + " N", Y = function (d) { return TOP + S * d; };
      function m3(x) { return t.num(x, Math.abs(x * 1000 - Math.round(x * 1000)) < 1e-9 ? 3 : 4) + " m"; }
      // the tinted ground of the panel that the reader chooses
      out.push(rect("fill-soft", PX[sel] - 80, 6, 160, H - 12, ' rx="4"'));
      // (a) one spring
      var b = Y(N0 + m.xone);
      ceiling(out, PX[0] - 26, PX[0] + 26, TOP);
      spring(out, PX[0], TOP, b, 7);
      load(out, PX[0], b, s);
      dashed(out, PX[0] - 10, PX[0] + 30, Y(N0));
      dim(out, PX[0] + 27, Y(N0), b);
      out.push(tx("num", PX[0] + 33, (Y(N0) + b) / 2 + 3.5, m3(m.xone), "start"));
      // (b) two in series: each stretches F/K, so the joint is F/K below its place with no load
      var j = Y(N0 + F / K), bs = Y(2 * N0 + m.xser), xl = PX[1] - 24;
      ceiling(out, PX[1] - 26, PX[1] + 26, TOP);
      spring(out, PX[1], TOP, j, 7);
      spring(out, PX[1], j, bs, 7);
      out.push('<circle class="dot" cx="' + f(PX[1]) + '" cy="' + f(j) + '" r="2.2"/>');
      load(out, PX[1], bs, s);
      dashed(out, PX[1] - 10, PX[1] + 30, Y(2 * N0));
      dim(out, PX[1] + 27, Y(2 * N0), bs);
      out.push(tx("num", PX[1] + 33, (Y(2 * N0) + bs) / 2 + 3.5, m3(m.xser), "start"));
      // the stretch of each spring, on the left: from the place of its lower end with no load to that end
      [[Y(N0), j], [j + S * N0, bs]].forEach(function (p) {
        dashed(out, xl - 4, PX[1] - 2, p[0]);
        dim(out, xl, p[0], p[1]);
        out.push(tx("num", xl - 6, (p[0] + p[1]) / 2 + 3.5, m3(F / K), "end"));
      });
      // (c) two in parallel, joined by a light bar with the load at its middle
      var bp = Y(N0 + m.xpar);
      ceiling(out, PX[2] - 34, PX[2] + 34, TOP);
      spring(out, PX[2] - PG, TOP, bp, 7);
      spring(out, PX[2] + PG, TOP, bp, 7);
      out.push(rect("ground", PX[2] - BAR, bp, 2 * BAR, 4, ' style="fill:var(--ink-3, #6b6b6b)"'));
      load(out, PX[2], bp + 4, s);
      dashed(out, PX[2] - 30, PX[2] + 40, Y(N0));
      dim(out, PX[2] + 37, Y(N0), bp);
      out.push(tx("num", PX[2] + 43, (Y(N0) + bp) / 2 + 3.5, m3(m.xpar), "start"));
      // the names of the panels and the spring constant of each set
      [["one", K], ["ser", m.kser], ["par", m.kpar]].forEach(function (p, i) {
        out.push(tx(i === sel ? "lab a" : "lab", PX[i], H - 26, NAMES[p[0]][vi]));
        out.push(tx("num", PX[i], H - 11, '<tspan class="it">k</tspan> = ' + t.num(p[1], 0) + " N/m"));
      });
      return out.join("");
    }
  };
})());
