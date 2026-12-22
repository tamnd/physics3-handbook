/* B1, chapter 4, fig:bdy-heart-pv. The model loop of the left heart of figs/B1/b1-04-heart-pv.py: filling from the
   end systolic volume ESV to the end diastolic volume EDV with p = 5 + 5 x^2 mmHg, x = (V - ESV)/(EDV - ESV);
   squeezing at EDV to the low pressure p_d; ejection from EDV to ESV with p = p_d + (p_s - p_d)/40 (a sin(pi s) + 15 s),
   with a found by bisection as in the program, so that the peak is p_s; relaxing at ESV. At 80/120 this is the
   ejection of the program, and its end is at 95 mmHg. W is the area of the loop by the shoelace formula on the 282
   points of the program, in mmHg mL times 133.322 Pa/mmHg and 1e-6 m^3/mL. V_s = EDV - ESV, Q = f_H V_s
   (eq:bdy-cardiac-output), P = W f_H, and Delta p V_s with the mean arterial pressure p_d + (p_s - p_d)/3 of the text.
   The axes run to 180 mL and 200 mmHg, so that every loop of the sliders fits. */
phbFigure("bdy-heart", (function () {
  var MMHG = 133.322387415, N = 141;
  var W = 360, H = 220, X0 = 48, X1 = 344, YB = 190, YT = 16, VM = 180, PM = 200;
  var AMP = (function () {                       // the bisection of the program, for 80/120
    var lo = 10, hi = 60, i, k, mid, mx, p;
    for (i = 0; i < 60; i++) {
      mid = (lo + hi) / 2; mx = -1e9;
      for (k = 0; k <= 2000; k++) {
        p = 80 + mid * Math.sin(Math.PI * k / 2000) + 15 * k / 2000;
        if (p > mx) mx = p;
      }
      if (mx > 120) hi = mid; else lo = mid;
    }
    return (lo + hi) / 2;
  })();
  var NAME = { en: ["filling", "squeeze", "ejection", "relax"], vi: ["đầy máu", "ép", "tống máu", "giãn"] };
  function PX(vol) { return X0 + (X1 - X0) * vol / VM; }
  function PY(p) { return YB - (YB - YT) * p / PM; }
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function up(c, x, y, s) {                     // a text turned to read upward, centred on (x, y)
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="middle" transform="rotate(-90 ' +
      f(x) + " " + f(y) + ')">' + s + "</text>";
  }
  function head(x, y, ux, uy) {                 // an arrow head at (x, y) in the direction (ux, uy) of the screen
    var n = Math.sqrt(ux * ux + uy * uy), h = 6, w = 3.2, bx, by;
    ux /= n; uy /= n; bx = x - ux * h; by = y - uy * h;
    return '<polygon class="force head" points="' + f(x) + "," + f(y) + " " + f(bx - uy * w) + "," + f(by + ux * w) +
      " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function loop(v) {
    var pts = [], k, x, s;
    for (k = 0; k < N; k++) {
      x = k / (N - 1);
      pts.push([v.esv + (v.edv - v.esv) * x, 5 + 5 * x * x]);
    }
    for (k = 0; k < N; k++) {
      s = k / (N - 1);
      pts.push([v.edv - (v.edv - v.esv) * s, v.pd + (v.ps - v.pd) / 40 * (AMP * Math.sin(Math.PI * s) + 15 * s)]);
    }
    return pts;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var pts = loop(v), a = 0, k, n = pts.length, vs = v.edv - v.esv, q = v.fh * vs / 1000;
      for (k = 0; k < n; k++) {
        var p1 = pts[k], p2 = pts[(k + 1) % n];
        a += p1[0] * p2[1] - p2[0] * p1[1];
      }
      var w = Math.abs(a) / 2 * 1e-6 * MMHG;
      return { vs: vs, q: q, w: w, p: w * v.fh / 60, wm: (v.pd + (v.ps - v.pd) / 3) * MMHG * vs * 1e-6,
        qr: Math.round(q), say: q < 4 ? "low" : q <= 7 ? "rest" : "hard" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      var names = NAME[t.lang === "vi" ? "vi" : "en"], pts = loop(v), n = pts.length, sc = [];
      for (k = 40; k <= PM; k += 40) out.push(ln("grid", X0, PY(k), X1, PY(k)));
      for (k = 0; k <= PM; k += 40) out.push(tx("num", X0 - 4, PY(k) + 3.5, String(k), "end"));
      for (k = 0; k <= VM; k += 30) out.push(ln("tick", PX(k), YB, PX(k), YB + 3), tx("num", PX(k), YB + 13, String(k)));
      for (k = 0; k < n; k++) sc.push(f(PX(pts[k][0])) + "," + f(PY(pts[k][1])));
      out.push('<polygon class="fill-soft" points="' + sc.join(" ") + '"/>');
      out.push('<polygon class="path" points="' + sc.join(" ") + '"/>');
      // the arrow heads on the four parts, anticlockwise
      var fm = pts[100], fa = pts[99], em = pts[N + 70], ea = pts[N + 69], pk = pts[N], k2;
      out.push(head(PX(fm[0]), PY(fm[1]), PX(fm[0]) - PX(fa[0]), PY(fm[1]) - PY(fa[1])));
      out.push(head(PX(v.edv), PY((10 + v.pd) / 2) - 3, 0, -1));
      out.push(head(PX(em[0]), PY(em[1]), PX(em[0]) - PX(ea[0]), PY(em[1]) - PY(ea[1])));
      out.push(head(PX(v.esv), PY((5 + v.pd) / 2) + 3, 0, 1));
      for (k2 = N; k2 < n; k2++) if (pts[k2][1] > pk[1]) pk = pts[k2];
      out.push(tx("lab", PX(v.esv + 0.38 * (v.edv - v.esv)), PY(5 + 5 * 0.38 * 0.38) - 4, names[0]));
      out.push(up("lab", PX(v.edv) + 12, PY((10 + v.pd) / 2), names[1]));
      out.push(tx("lab", PX(pk[0]), PY(pk[1]) - 6, names[2]));
      out.push(up("lab", PX(v.esv) - 7, PY((5 + v.pd) / 2), names[3]));
      out.push(tx("lab", PX((v.esv + v.edv) / 2), PY((10 + v.pd) / 2) + 4,
        '<tspan class="it">W</tspan> = ' + t.num(m.w, 2) + " J"));
      out.push(ln("axis", X0, YB, X1, YB), ln("axis", X0, YB, X0, YT - 6));
      out.push(tx("lab", X0 + 5, YT - 4, '<tspan class="it">p</tspan> (mmHg)', "start"));
      out.push(tx("lab", X1, H - 4, '<tspan class="it">V</tspan> (mL)', "end"));
      return out.join("");
    },
  };
})());
