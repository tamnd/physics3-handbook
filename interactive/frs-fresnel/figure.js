/* E3, chapter 6, fig:frs-coefficients. The Fresnel coefficients against the angle of incidence (eq:frs-s,
   eq:frs-p), with the reference directions of the book (Griffiths), so that r_s = r_p at normal incidence:
     r_s = (n1 c1 - n2 c2)/(n1 c1 + n2 c2),  t_s = 2 n1 c1/(n1 c1 + n2 c2),
     r_p = (n1 c2 - n2 c1)/(n1 c2 + n2 c1),  t_p = 2 n1 c1/(n1 c2 + n2 c1),
   with c1 = cos theta_1, c2 = cos theta_2 and n1 sin theta_1 = n2 sin theta_2 (eq:rfr-snell). The reflectances
   and transmittances follow eq:frs-rt: R = r^2, T = (n2 c2/(n1 c1)) t^2.
   The reader sets theta_1 and the two indices. (a) The light goes from n1 into n2; (b) it goes the other way,
   from n2 into n1, with the same curves as a function of its own angle of incidence. A panel where the light
   comes from the denser side ends at the critical angle (dashed); beyond it the light is totally reflected and
   the coefficients are complex (the second half of the chapter). In (a) a dashed line and four dots mark theta_1.
   At the start values, theta_1 = 0, n1 = 1 and n2 = 1.5168, the figure is the still picture
   figs/E3/e3-06-coefficients.py with the dots at normal incidence: r = -0.20534, t = 0.79466, R = 0.04216. */
phbFigure("frs-fresnel", (function () {
  var W = 400, H = 250, R = Math.PI / 180;
  var PT = 34, PB = 200;                                   // the top and the bottom of both plots
  var PX = [[40, 178], [234, 372]];                       // the left and the right edge of (a) and (b)
  var WORDS = {
    en: { deg: "degrees", total: "total reflection" },
    vi: { deg: "độ", total: "phản xạ toàn phần" },
  };

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function sym(a, k) { return '<tspan class="it">' + a + '</tspan><tspan class="sub" dy="3">' + k + '</tspan><tspan dy="-3">\u200a</tspan>'; }

  // The coefficients for light from the index a into the index b at the angle th (degrees); null beyond the
  // critical angle.
  function coef(a, b, th) {
    var s1 = Math.sin(th * R), c1 = Math.cos(th * R), s2 = a * s1 / b;
    if (s2 > 1 + 1e-12) return null;
    var c2 = Math.sqrt(Math.max(0, 1 - s2 * s2));
    var ds = a * c1 + b * c2, dp = a * c2 + b * c1;
    var rs = ds > 0 ? (a * c1 - b * c2) / ds : 0, ts = ds > 0 ? 2 * a * c1 / ds : 1;
    var rp = dp > 0 ? (a * c2 - b * c1) / dp : 0, tp = dp > 0 ? 2 * a * c1 / dp : 1;
    var k = c1 > 0 ? b * c2 / (a * c1) : 0;
    return { th2: Math.asin(Math.min(1, s2)) / R, rs: rs, rp: rp, ts: ts, tp: tp,
             Rs: rs * rs, Rp: rp * rp, Ts: k * ts * ts, Tp: k * tp * tp };
  }

  function idx(t, x) { return t.num(x, 4).replace(/([.,]\d\d\d*?)0+$/, "$1"); }

  // One plot: light from a (named na) into b (named nb), in the panel i; mark the angle th if it is not null.
  function panel(i, a, b, na, nb, th, tag, t, w) {
    var out = [], x0 = PX[i][0], x1 = PX[i][1], k;
    var tc = a > b ? Math.asin(b / a) / R : null, top = tc === null ? 90 : tc, n = 360, pts = [];
    for (k = 0; k <= n; k++) {
      var q = top * k / n;
      if (tc === null && q > 89.95) q = 89.95;
      pts.push([q, coef(a, b, q)]);
    }
    var tmax = 0;
    pts.forEach(function (p) { if (p[1]) tmax = Math.max(tmax, p[1].ts, p[1].tp); });
    var ymax = tmax <= 1 + 1e-9 ? 1 : Math.ceil(tmax * 10 + 1) / 10;
    function X(q) { return x0 + (x1 - x0) * q / top; }
    function Y(y) { return PB - (PB - PT) * (y + 1) / (ymax + 1); }
    // the grid, the axes and the numbers
    var ys = ymax === 1 ? [-1, -0.5, 0, 0.5, 1] : [];
    for (k = -1; k <= ymax + 1e-9 && ymax > 1; k++) ys.push(k);
    ys.forEach(function (y) {
      if (y !== 0) out.push(ln("grid", x0, Y(y), x1, Y(y)));
      out.push(tx("num", x0 - 4, Y(y) + 3.5, t.num(y, y === Math.round(y) ? 0 : 1), "end"));
    });
    out.push(ln("muted", x0, Y(0), x1, Y(0)));
    out.push(ln("axis", x0, PB, x1, PB), ln("axis", x0, PB, x0, PT));
    var step = tc === null ? 30 : 10;
    for (k = 0; k <= top + 1e-9; k += step) {
      out.push(ln("tick", X(k), PB, X(k), PB - 4), tx("num", X(k), PB + 13, String(k)));
    }
    if (tc !== null) {
      out.push(ln("ref", X(tc), PT, X(tc), PB));
      out.push(tx("lab", X(tc) - 3, PB + 26, sym("θ", "c") + " = " + t.num(tc, 1) + "°", "end"));
    }
    out.push(tx("lab", tc === null ? (x0 + x1) / 2 : x0, PB + 26, sym("θ", "1") + " (" + w.deg + ")",
      tc === null ? "middle" : "start"));
    // the title: the two indices in the order the light meets them
    out.push(tx("lab", x0 - 34, 14, tag + " " + sym("n", na) + " = " + idx(t, a) + " → " + sym("n", nb) + " = " +
      idx(t, b), "start"));
    // the four curves: r solid, t dashed; s in the accent colour, p in ink
    var curves = [["rs", "path", "", "r", "s", "lab a"], ["rp", "line", "", "r", "p", "lab"],
                  ["ts", "path", ' style="stroke-dasharray:5 3"', "t", "s", "lab a"],
                  ["tp", "line", ' style="stroke-dasharray:5 3"', "t", "p", "lab"]];
    var ends = [];
    curves.forEach(function (c) {
      var line = [];
      pts.forEach(function (p) { if (p[1]) line.push(f(X(p[0])) + "," + f(Y(p[1][c[0]]))); });
      out.push('<polyline class="' + c[1] + '" points="' + line.join(" ") + '"' + c[2] + "/>");
      var last = pts[pts.length - 1][1];
      ends.push({ y: Y(last[c[0]]), c: c });
    });
    // the names at the right ends of the curves, at least 12 px apart and clear of the numbers of the axis
    ends.sort(function (p, q) { return p.y - q.y; });
    for (k = 1; k < ends.length; k++) ends[k].y = Math.max(ends[k].y, ends[k - 1].y + 12);
    var over = ends[ends.length - 1].y - (PB - 5);
    if (over > 0) ends.forEach(function (e) { e.y -= over; });
    for (k = ends.length - 2; k >= 0; k--) ends[k].y = Math.min(ends[k].y, ends[k + 1].y - 12);
    ends.forEach(function (e) { out.push(tx(e.c[5], x1 + 4, e.y + 4, sym(e.c[3], e.c[4]), "start")); });
    // the angle of the reader
    if (th !== null) {
      var m = th <= top ? coef(a, b, th) : null;
      if (m) {
        out.push(ln("ref", X(th), PT, X(th), PB));
        curves.forEach(function (c) {
          out.push('<circle class="dot-a" cx="' + f(X(th)) + '" cy="' + f(Y(m[c[0]])) + '" r="2.6"/>');
        });
        out.push(tx("lab a", Math.min(Math.max(X(th), x0 + 22), x1 - 32), PT - 6, sym("θ", "1") + " = " +
          t.num(th, 1) + "°"));
      } else {
        out.push(tx("lab a", x1, PT - 6, sym("θ", "1") + " = " + t.num(th, 1) + "°: " + w.total, "end"));
      }
    }
    return out.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = v.n1, b = v.n2, th = Math.max(0, Math.min(89.9, v.th)), c = coef(a, b, th);
      var tc = a > b ? Math.asin(b / a) / R : null;
      var say = a === b ? "same" : !c ? "total" : a < b ? "out" : "in";
      if (!c) {
        return { n1: a, n2: b, th2: null, rs: null, rp: null, ts: null, tp: null, Rs: 1, Rp: 1, Ts: 0, Tp: 0,
                 tc: tc, say: say };
      }
      return { n1: a, n2: b, th2: c.th2, rs: c.rs, rp: c.rp, ts: c.ts, tp: c.tp, Rs: c.Rs, Rp: c.Rp, Ts: c.Ts,
               Tp: c.Tp, tc: tc, say: say };
    },
    draw: function (v, m, t) {
      var w = WORDS[t.lang] || WORDS.en, th = Math.max(0, Math.min(89.9, v.th));
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' +
        panel(0, v.n1, v.n2, "1", "2", th, "(a)", t, w) + panel(1, v.n2, v.n1, "2", "1", null, "(b)", t, w);
    },
  };
})());
