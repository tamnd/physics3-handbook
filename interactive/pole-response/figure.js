/* F4, chapter 5, fig:lpl-pole-response. Where the poles of H(s) = 1/((s - sigma)^2 + omega^2) sit sets how the
   impulse response h(t) behaves. The reader sets sigma, the real part of the poles s = sigma +- i omega, and omega,
   their height.
   (a) The s plane, Re s from -2 to 1 and Im s from -4.5 to 4.5, with the left half plane shaded and marked stable;
   the two poles are accent crosses (one cross for the double pole at sigma when omega = 0).
   (b) h(t) = e^(sigma t) sin(omega t)/omega (accent), or t e^(sigma t) when omega = 0, for t from 0 to 20 s, with
   the envelope +-e^(sigma t)/omega dashed when omega > 0. The vertical scale is the largest |h| over the panel for
   sigma <= 0; for sigma > 0 it is the largest |h| up to t = ln 8/sigma, where the envelope has grown 8 times, and the
   curve and the envelope end where the curve first leaves the panel, with a label "grows without bound" set in an
   empty place near that end.
   The decay time is 1/|sigma| for sigma < 0, the time to grow by e is 1/sigma for sigma > 0, and the period of the
   ring is 2 pi/omega for omega > 0. Computed from a formula, not simulated. At the start, sigma = -0.3/s and
   omega = 2 rad/s, the figure is the still picture figs/F4/f4-05-pole-response.py: decay time 3.333 s and period
   pi s. */
phbFigure("pole-response", (function () {
  var W = 400, H = 240;
  var AS = 20, AX = 74, AY = 114;                            // (a): the origin and px per 1/s
  var BX0 = 172, BX1 = 388, BT = 30, BB = 200, TMAX = 20;    // (b): t from 0 to 20 s
  var EPS = 1e-9;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function poly(c, pts) { return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>'; }
  function ZX(x) { return AX + AS * x; }
  function ZY(y) { return AY - AS * y; }
  function h(tt, s, w) {
    return w > EPS ? Math.exp(s * tt) * Math.sin(w * tt) / w : tt * Math.exp(s * tt);
  }
  function minus(s) { return s.charAt(0) === "-" ? "−" + s.slice(1) : s; }
  // the parts of a sampled curve that lie inside lo <= y <= hi, with the points where it crosses the edges
  function clip(ts, ys, lo, hi) {
    var segs = [], cur = [], i;
    function edge(i, b) {
      var a = (b - ys[i - 1]) / (ys[i] - ys[i - 1]);
      return [ts[i - 1] + a * (ts[i] - ts[i - 1]), b];
    }
    for (i = 0; i < ts.length; i++) {
      var y = ys[i], inn = y >= lo && y <= hi;
      if (i > 0) {
        var p = ys[i - 1], pin = p >= lo && p <= hi;
        if (inn && !pin) cur.push(edge(i, p > hi ? hi : lo));
        if (!inn && pin) { cur.push(edge(i, y > hi ? hi : lo)); segs.push(cur); cur = []; }
        if (!inn && !pin && (p - hi) * (y - hi) < 0 && (p - lo) * (y - lo) < 0) {
          segs.push([edge(i, p > hi ? hi : lo), edge(i, y > hi ? hi : lo)]);
        }
      }
      if (inn) cur.push([ts[i], y]);
    }
    if (cur.length) segs.push(cur);
    return segs.filter(function (q) { return q.length > 1; });
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = Math.max(-1.5, Math.min(0.5, v.sigma)), w = Math.max(0, Math.min(4, v.omega));
      var ring = w > EPS, say;
      if (s < -EPS) say = ring ? "decay" : "creep";
      else if (s > EPS) say = ring ? "grow" : "climb";
      else say = ring ? "edge" : "ramp";
      return { decay: s < -EPS ? -1 / s : null, grow: s > EPS ? 1 / s : null, period: ring ? 2 * Math.PI / w : null,
               say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      var s = Math.max(-1.5, Math.min(0.5, v.sigma)), w = Math.max(0, Math.min(4, v.omega)), vi = t.lang === "vi";
      // (a) the s plane, the left half shaded
      out.push('<rect class="fill-soft" x="' + f(ZX(-2)) + '" y="' + f(ZY(4.5)) + '" width="' + f(2 * AS) +
        '" height="' + f(9 * AS) + '"/>');
      out.push(ln("axis", ZX(-2), AY, ZX(1), AY), ln("axis", AX, ZY(-4.5), AX, ZY(4.5)));
      out.push(ln("axis", ZX(-2), ZY(-4.5), ZX(-2), ZY(4.5)));
      [-4, -2, 2, 4].forEach(function (y) {
        out.push(ln("tick", ZX(-2), ZY(y), ZX(-2) + 4, ZY(y)), ln("tick", AX - 3, ZY(y), AX + 3, ZY(y)));
        out.push(tx("num", ZX(-2) - 4, ZY(y) + 3.5, minus(String(y)), "end"));
      });
      out.push(ln("axis", ZX(-2), ZY(-4.5), ZX(1), ZY(-4.5)));
      [-1, 0, 1].forEach(function (x) {
        if (x) out.push(ln("tick", ZX(x), AY - 3, ZX(x), AY + 3));
        out.push(ln("tick", ZX(x), ZY(-4.5), ZX(x), ZY(-4.5) - 4), tx("num", ZX(x), ZY(-4.5) + 12, minus(String(x))));
      });
      out.push(tx("lab", ZX(1) + 4, AY + 4, "Re " + it("s"), "start"), tx("lab", AX, ZY(4.5) - 6, "Im " + it("s")));
      out.push(tx("lab", ZX(-1), ZY(-4.5) + 28, vi ? "ổn định" : "stable"));
      [w, -w].forEach(function (y, i) {
        if (i && w <= EPS) return;
        var x = ZX(s), yy = ZY(y);
        out.push(ln("path", x - 4, yy - 4, x + 4, yy + 4), ln("path", x - 4, yy + 4, x + 4, yy - 4));
      });
      out.push(tx("lab", 8, 14, "(a)", "start"), tx("lab", BX0 - 34, 14, "(b)", "start"));
      // (b) h(t); the scale is the largest |h| up to tg, all the panel when sigma <= 0
      var n = 600, ts = [], ys = [], A = 0, tg = s > EPS ? Math.log(8) / s : TMAX;
      for (k = 0; k <= n; k++) {
        var tt = TMAX * k / n;
        ts.push(tt); ys.push(h(tt, s, w));
        if (tt <= tg) A = Math.max(A, Math.abs(ys[k]));
      }
      var R = 1.12 * A, p10 = Math.pow(10, Math.floor(Math.log(R / 2) / Math.LN10)), u = R / 2 / p10;
      var step = (u >= 5 ? 5 : u >= 2 ? 2 : 1) * p10, dig = step >= 1 ? 0 : step >= 0.1 ? 1 : 2;
      function PX(x) { return BX0 + (BX1 - BX0) * x / TMAX; }
      function PY(y) { return (BT + BB) / 2 - (BB - BT) / 2 * y / R; }
      for (k = 1; k * step <= R; k++) {
        out.push(ln("grid", PX(0), PY(k * step), PX(TMAX), PY(k * step)));
        out.push(ln("grid", PX(0), PY(-k * step), PX(TMAX), PY(-k * step)));
        out.push(tx("num", PX(0) - 4, PY(k * step) + 3.5, t.num(k * step, dig), "end"));
        out.push(tx("num", PX(0) - 4, PY(-k * step) + 3.5, "−" + t.num(k * step, dig), "end"));
      }
      out.push(tx("num", PX(0) - 4, PY(0) + 3.5, "0", "end"));
      out.push(ln("axis", PX(0), PY(0), PX(TMAX), PY(0)), ln("axis", PX(0), BB, PX(0), BT));
      for (k = 5; k <= TMAX; k += 5) {
        out.push(ln("tick", PX(k), PY(0) - 3, PX(k), PY(0) + 3), tx("num", PX(k), BB + 13, String(k)));
        out.push(ln("tick", PX(k), BB, PX(k), BB - 3));
      }
      out.push(ln("axis", PX(0), BB, PX(TMAX), BB), tx("num", PX(0), BB + 13, "0"));
      out.push(tx("lab", PX(TMAX), BB + 27, it("t") + " (s)", "end"), tx("lab", PX(0) + 6, BT - 6, it("h"), "start"));
      // for sigma > 0 the curve ends where it first leaves the panel, and a label in an empty place says so
      var tend = TMAX, gone = false, cols = [];          // cols[x]: the y spans the curves cover in column x
      for (k = 1; s > EPS && k <= n; k++) {
        if (Math.abs(ys[k]) > R) {
          var b = ys[k] > 0 ? R : -R, q = (b - ys[k - 1]) / (ys[k] - ys[k - 1]);
          tend = ts[k - 1] + q * (ts[k] - ts[k - 1]);
          ts = ts.slice(0, k).concat([tend]);
          ys = ys.slice(0, k).concat([b]);
          gone = true;
          break;
        }
      }
      function draw(c, segs) {
        segs.forEach(function (q) {
          var xy = q.map(function (p) { return [PX(p[0]), PY(p[1])]; });
          for (var i = 1; i < xy.length; i++) {
            var lo = Math.min(xy[i - 1][1], xy[i][1]), hi = Math.max(xy[i - 1][1], xy[i][1]);
            for (var cx = Math.floor(Math.min(xy[i - 1][0], xy[i][0])); cx <= Math.max(xy[i - 1][0], xy[i][0]); cx++) {
              (cols[cx] = cols[cx] || []).push([lo, hi]);
            }
          }
          out.push(poly(c, xy.map(function (p) { return f(p[0]) + "," + f(p[1]); })));
        });
      }
      if (w > EPS) {
        var et = [], up = [], dn = [];
        for (k = 0; k <= 200; k++) {
          et.push(tend * k / 200);
          up.push(Math.exp(s * tend * k / 200) / w);
          dn.push(-up[k]);
        }
        draw("ref", clip(et, up, -R, R));
        draw("ref", clip(et, dn, -R, R));
      }
      draw("path", clip(ts, ys, -R, R));
      if (gone) {
        var words = vi ? ["tăng không", "giới hạn"] : ["grows without", "bound"];
        var ex = PX(tend), ey = PY(ys[ys.length - 1]);
        var cand = [], best = null, x0, yb, nl;
        var free = function (c) {
          if (c.y1 < PY(0) + 5 && c.y2 > PY(0) - 5) return false;
          for (var cx = Math.floor(c.x1 - 4); cx <= c.x2 + 4; cx++) {
            if ((cols[cx] || []).some(function (r) { return r[1] >= c.y1 - 4 && r[0] <= c.y2 + 4; })) return false;
          }
          return true;
        };
        for (nl = 1; nl <= 2; nl++) {
          var lines = nl === 1 ? [words.join(" ")] : words;
          var wid = 5.2 * Math.max.apply(null, lines.map(function (l) { return l.length; }));
          for (x0 = PX(0) + 6; x0 + wid <= BX1 - 2; x0 += 6) {
            for (yb = BT + 13; yb + 13 * (nl - 1) + 3 <= BB - 4; yb += 4) {
              var c = { x: x0, y: yb, lines: lines, x1: x0, x2: x0 + wid, y1: yb - 9, y2: yb + 13 * (nl - 1) + 3 };
              c.d = Math.abs(x0 - ex - 8) + Math.abs((c.y1 + c.y2) / 2 - ey) + (nl - 1) * 20;
              cand.push(c);
            }
          }
        }
        cand.sort(function (p, q) { return p.d - q.d; });
        for (k = 0; k < cand.length && !best; k++) if (free(cand[k])) best = cand[k];
        if (best) best.lines.forEach(function (l, i) { out.push(tx("lab a", best.x, best.y + 13 * i, l, "start")); });
      }
      out.push(tx("lab a", PX(TMAX), 14, it("σ") + " = " + minus(t.num(s, 2)) + "/s, " + it("ω") + " = " +
        t.num(w, 1) + " rad/s", "end"));
      return out.join("");
    },
  };
})());
