/* T1, chapter 14, fig:stt-selector. The drum of ex:stt-rotor, 0.200 m long with a groove that winds by 5.0 degrees.
   Above, the groove laid out flat, as seen by someone who turns with the drum: an atom of speed v drifts by the angle
   omega x / v at the place x, eq:stt-selector, and stops at the first wall. The groove is drawn 1.5 degrees wide. Below,
   the intensity against the speed that passes, eq:stt-beam with its peak at 20, and the present setting. */
phbFigure("stt-helix", (function () {
  var W = 380, H = 330, X0 = 46, X1 = 312, L = 0.2, PHI = 5, HALF = 0.75, R = 8.314462618;
  var A0 = 128, A1 = 34, Y0 = 290, Y1 = 178, VMAX = 1200, ATOMS = [200, 400, 600, 800];

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function speed(r) { return r * 2 * Math.PI / 60 * L / (PHI * Math.PI / 180); }
  function best(v) { return Math.sqrt(4 * R * v.t / (v.g === 1 ? 0.0390983 : 0.20438)); }
  function law(y) { return 20 * Math.pow(y, 4) * Math.exp(2 * (1 - y * y)); }
  // how far an atom of speed s gets, as a part of the drum, when the drum passes v0
  function reach(s, v0) {
    var d = PHI * Math.abs(v0 / s - 1);
    return d <= HALF ? 1 : HALF / d;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var v0 = speed(v.r), vm = best(v), y = v0 / vm;
      return { v0: v0, vm: vm, i: law(y), say: y < 0.95 ? "slow" : y > 1.05 ? "fast" : "peak" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", k, pts = [], out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function gx(x) { return X0 + (X1 - X0) * x; }
      function gy(a) { return A0 - (A0 - A1) * a / PHI; }
      function sx(s) { return X0 + (X1 + 20 - X0) * s / VMAX; }
      function sy(i) { return Y0 - (Y0 - Y1) * i / 20; }
      // the groove
      out.push('<path class="soft" d="M' + f(gx(0)) + " " + f(gy(-HALF)) + "L" + f(gx(1)) + " " + f(gy(PHI - HALF)) +
        "L" + f(gx(1)) + " " + f(gy(PHI + HALF)) + "L" + f(gx(0)) + " " + f(gy(HALF)) + 'Z"/>');
      out.push(ln("axis", gx(0), gy(-HALF), gx(1), gy(PHI - HALF)), ln("axis", gx(0), gy(HALF), gx(1), gy(PHI + HALF)));
      ATOMS.forEach(function (s) {
        var p = reach(s, m.v0), a = PHI * p * m.v0 / s;
        out.push(ln(p === 1 ? "line" : "ref", gx(0), gy(0), gx(p), gy(a)));
        out.push('<circle class="dot" cx="' + f(gx(p)) + '" cy="' + f(gy(a)) + '" r="3"/>');
        if (p === 1) out.push(tx("lab", gx(1) + 7, gy(a) + 3.5, t.num(s, 0) + " m/s", "start"));
      });
      out.push(tx("lab", X0 - 20, 15, vi ? "rãnh trải phẳng, với các nguyên tử 200, 400, 600 và 800 m/s"
        : "the groove laid flat, with atoms of 200, 400, 600 and 800 m/s", "start"));
      // the intensity
      [0, 200, 400, 600, 800, 1000, 1200].forEach(function (s) {
        out.push(ln("grid", sx(s), Y0, sx(s), Y1), tx("num", sx(s), Y0 + 15, t.num(s, 0)));
      });
      [0, 10, 20].forEach(function (i) {
        out.push(ln("grid", X0, sy(i), sx(VMAX), sy(i)), tx("num", X0 - 5, sy(i) + 3.5, t.num(i, 0), "end"));
      });
      for (k = 0; k <= 150; k++) pts.push((k ? "L" : "M") + f(sx(8 * k)) + " " + f(sy(law(8 * k / m.vm))));
      out.push('<path class="line" d="' + pts.join("") + '"/>');
      out.push(ln("axis", X0, Y0, sx(VMAX) + 8, Y0), ln("axis", X0, Y0, X0, Y1 - 8));
      out.push(ln("ref", sx(m.v0), Y0, sx(m.v0), sy(m.i)));
      out.push('<circle class="dot" cx="' + f(sx(m.v0)) + '" cy="' + f(sy(m.i)) + '" r="4"/>');
      out.push(tx("lab", X0 - 20, Y1 - 15, vi ? "cường độ ở máy đếm" : "intensity at the detector", "start"),
        tx("lab", sx(VMAX) + 8, Y0 + 32, vi ? "tốc độ lọt qua (m/s)" : "speed that passes (m/s)", "end"));
      return out.join("");
    },
  };
})());
