/* M2, chapter 12, fig:itf-phased-array. Eight speakers 0.20 m apart in a vertical column at 1.00 kHz (lambda =
   0.343 m); each starts phi0 later in phase than the one below it. Far away, with psi = k d sin(theta) - phi0, the
   intensity is I/(N^2 I1) = [sin(N psi/2)/(N sin(psi/2))]^2, and the beam points at sin(theta0) = phi0/(k d).
   (a) The delays as bars, the right halves of the wavelets, each smaller by the path v dt it has lost, and the red
   wavefront that touches them all. (b) The beam on a polar plot of the front half plane: the live beam in red, the
   beam of the still picture, figs/M2/m2-12-phased-array.py (phi0 = 105 degrees), in grey, and the beam in phase
   dashed; the live beam replaces its grey twin. The names stand in a corner that no beam can reach. */
phbFigure("itf-phased-array", (function () {
  var N = 8, D = 0.2, LAM = 0.343, KD = 2 * Math.PI * D / LAM, R0 = 1.2;
  var W = 340, H = 240, CXA = 54, CY = 120, S = 52, CXP = 180, RP = 96;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function deg(x) { return x * 180 / Math.PI; }
  function rel(th, phi0) {
    var psi = KD * Math.sin(th) - phi0 * Math.PI / 180, h = psi / 2, s = Math.sin(h);
    return Math.abs(s) < 1e-12 ? 1 : Math.pow(Math.sin(N * h) / (N * s), 2);
  }
  function lobe(c, phi0) {
    var pts = [];
    for (var k = 0; k <= 720; k++) {
      var th = (-90 + k / 4) * Math.PI / 180, r = RP * rel(th, phi0);
      pts.push(f(CXP + r * Math.cos(th)) + "," + f(CY - r * Math.sin(th)));
    }
    return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>';
  }
  function minus(x) { return x < 0 ? "−" + Math.abs(x) : String(x); }
  function phiname(p) {
    return '<tspan class="it">φ</tspan><tspan class="sub" dy="3">0</tspan><tspan dy="-3"> = ' + minus(p) + "°</tspan>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s0 = v.phi0 * Math.PI / 180 / KD, q = LAM / (N * D), sg = s0 - (s0 < 0 ? -1 : 1) * LAM / D;
      var m = { th0: deg(Math.asin(s0)), dt: v.phi0 / 360 * 1000, w: deg(Math.asin(s0 + q)) - deg(Math.asin(s0 - q)) };
      m.adt = Math.round(Math.abs(m.dt));
      m.ath0 = Math.round(Math.abs(m.th0));
      m.athg = Math.abs(sg) <= 1 ? Math.round(Math.abs(deg(Math.asin(sg)))) : 0;
      m.say = v.phi0 === 0 ? "inphase" : Math.abs(sg) <= 1 ? "grating" : v.phi0 > 0 ? "up" : "down";
      return m;
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], j, k;
      var s0 = Math.sin(m.th0 * Math.PI / 180), c0 = Math.cos(m.th0 * Math.PI / 180), low = Math.min(0, (N - 1) * D * s0);
      var ys = [], rs = [], qx = [], qy = [];
      for (j = 0; j < N; j++) {
        ys.push(CY + (3.5 - j) * D * S);
        rs.push(S * (R0 - (j * D * s0 - low)));
        qx.push(CXA + rs[j] * c0);
        qy.push(ys[j] - rs[j] * s0);
      }
      // (a) the delays, the wavelets and the wavefront
      out.push(tx("num", 28, ys[N - 1] - 12, t.lang === "vi" ? "trễ" : "delay"));
      for (j = 0; j < N; j++) {
        var L = 26 * (j * D * s0 - low);
        if (L > 0.3) out.push('<rect class="fill-ink" x="' + f(44 - L) + '" y="' + f(ys[j] - 1.5) + '" width="' + f(L) + '" height="3"/>');
        out.push('<path class="muted" d="M' + f(CXA) + "," + f(ys[j] - rs[j]) + " A" + f(rs[j]) + "," + f(rs[j]) +
          " 0 0 1 " + f(CXA) + "," + f(ys[j] + rs[j]) + '"/>');
      }
      out.push(ln("axis", CXA, ys[0] + 6, CXA, ys[N - 1] - 6));
      for (j = 0; j < N; j++) out.push('<circle class="dot" cx="' + f(CXA) + '" cy="' + f(ys[j]) + '" r="2.6"/>');
      var ex = -s0 * 8, ey = -c0 * 8;   // along the wavefront, upward
      out.push(ln("path", qx[0] - ex, qy[0] - ey, qx[N - 1] + ex, qy[N - 1] + ey));
      var mx = (qx[0] + qx[N - 1]) / 2, my = (qy[0] + qy[N - 1]) / 2, ax = mx + 20 * c0, ay = my - 20 * s0;
      out.push(ln("force", mx, my, ax - 5 * c0, ay + 5 * s0));
      out.push('<polygon class="fill-a" points="' + f(ax) + "," + f(ay) + " " + f(ax - 7 * c0 - 3 * s0) + "," +
        f(ay + 7 * s0 - 3 * c0) + " " + f(ax - 7 * c0 + 3 * s0) + "," + f(ay + 7 * s0 + 3 * c0) + '"/>');
      // (b) the polar grid and the beams
      [0.5, 1].forEach(function (r) {
        out.push('<path class="grid" d="M' + f(CXP) + "," + f(CY - r * RP) + " A" + f(r * RP) + "," + f(r * RP) +
          " 0 0 1 " + f(CXP) + "," + f(CY + r * RP) + '"/>');
      });
      for (k = -90; k <= 90; k += 30) {
        var a = k * Math.PI / 180;
        out.push(ln("grid", CXP, CY, CXP + RP * Math.cos(a), CY - RP * Math.sin(a)));
        out.push(tx("num", CXP + 1.12 * RP * Math.cos(a), CY - 1.12 * RP * Math.sin(a) + 3.5, minus(k) + "°"));
      }
      var refs = [[0, "ref"], [105, "muted"]].filter(function (r) { return r[0] !== v.phi0; });
      refs.forEach(function (r) { out.push(lobe(r[1], r[0])); });
      out.push(lobe("path", v.phi0));
      out.push('<circle class="dot" cx="' + f(CXP) + '" cy="' + f(CY) + '" r="2"/>');
      // the names, in the corner below the ray of -30 degrees
      var rows = refs.map(function (r) { return [r[1], r[0] === 0 ? (t.lang === "vi" ? "cùng pha" : "in phase") : phiname(r[0]), "num"]; });
      rows.push(["path", phiname(v.phi0), "num a"]);
      rows.forEach(function (r, i) {
        var y = H - 6 - 13 * (rows.length - 1 - i);
        out.push(ln(r[0], 262, y - 3.5, 278, y - 3.5), tx(r[2], 282, y, r[1], "start"));
      });
      return out.join("");
    },
  };
})());
