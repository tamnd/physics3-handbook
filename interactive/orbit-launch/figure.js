/* M1, chapter 12, fig:launch-family. A planet launched at the distance r0 = 1 from the Sun with the speed k v_c, at a
   right angle to the line to the Sun, with GM = 1. Then e = |k^2 - 1| and, for k < sqrt(2), a = 1 / (2 - k^2)
   (eq:launch-orbit). A closed orbit comes from the WebAssembly bundle of M1 (sims/web/M1), which runs the model of
   sims/M1/orbit: phbSim.orbit.track gives 361 points of the two bodies over one period of velocity Verlet with 36000
   steps, from the nearest point. Two equal masses of 1/2 make the relative orbit the orbit of one planet about a fixed
   Sun with GM = 1, so the period in units of the circular period 2 pi is T = a^(3/2). For k < 1 the launch point is the
   farthest point, so the track turns by a half turn. An open orbit (k >= sqrt(2)) is the conic
   r(theta) = k^2 / (1 + (k^2 - 1) cos theta). The picture is the one of the orbit figure of phb. */
phbFigure("orbit-launch", (function () {
  var SX = 210, SY = 120, U = 40, W = 300, H = 240, STEPS = 360, MAX = 12;
  var VERLET = 0, WORK = 36000;

  // The points of a curve in units of r0, with the pen lifted beyond MAX.
  function line(pts, f2) {
    var out = [], pen = false;
    for (var i = 0; i < pts.length; i += 2) {
      var x = pts[i], y = pts[i + 1];
      if (!(x * x + y * y <= MAX * MAX)) { pen = false; continue; }
      out.push((pen ? "L" : "M") + f2(SX + x * U) + "," + f2(SY - y * U));
      pen = true;
    }
    return out.join(" ");
  }

  function conic(k) {
    var k2 = k * k, out = [];
    for (var i = 0; i <= STEPS; i++) {
      var t = 2 * Math.PI * i / STEPS;
      var d = 1 + (k2 - 1) * Math.cos(t);
      var r = d > 1e-9 ? k2 / d : Infinity;
      out.push(r * Math.cos(t), r * Math.sin(t));
    }
    return out;
  }

  function arrow(k, f2) {
    var x = SX + U, y0 = SY, y1 = SY - 34 * k, head = 6;
    return '<line class="vel" x1="' + f2(x) + '" y1="' + f2(y0) + '" x2="' + f2(x) + '" y2="' + f2(y1 + head) + '"/>' +
      '<polygon class="vel head" points="' + f2(x) + "," + f2(y1) + " " + f2(x - 3.5) + "," + f2(y1 + head + 1) +
      " " + f2(x + 3.5) + "," + f2(y1 + head + 1) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = v.k100 / 100, k2 = k * k, e = Math.abs(k2 - 1);
      var a = k2 < 2 ? 1 / (2 - k2) : null;
      var m = { k: k, e: e, a: a, T: null, far: null, path: null };
      if (a !== null) {
        var T = phbSim.orbit.period(0.5, 0.5, a);
        var track = phbSim.orbit.track(0.5, 0.5, a, e, VERLET, WORK, STEPS);
        if (T === null || track === null) throw new Error("the bundle M1 refuses a = " + a + ", e = " + e);
        var turn = k < 1 ? -1 : 1, path = [], far = 0;
        for (var i = 0; i < track.length; i += 4) {
          var x = track[i + 2] - track[i], y = track[i + 3] - track[i + 1];
          far = Math.max(far, Math.sqrt(x * x + y * y));
          path.push(turn * x, turn * y);
        }
        m.T = T / (2 * Math.PI);
        m.far = far;
        m.path = path;
      }
      m.say = e < 1e-9 ? "circle" : a === null ? "open" : k < 1 ? "inside" : "outside";
      return m;
    },
    draw: function (v, m, t) {
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' +
        '<line class="axis" x1="0" y1="' + SY + '" x2="' + W + '" y2="' + SY + '"/>' +
        '<circle class="ref" cx="' + SX + '" cy="' + SY + '" r="' + U + '"/>' +
        '<path class="path" d="' + line(m.path || conic(m.k), t.f2) + '"/>' + arrow(m.k, t.f2) +
        '<circle class="sun" cx="' + SX + '" cy="' + SY + '" r="7"/>' +
        '<circle class="planet" cx="' + (SX + U) + '" cy="' + SY + '" r="3.6"/>' +
        '<text class="lab" x="' + SX + '" y="' + (SY + 22) + '" text-anchor="middle">' +
        (t.lang === "vi" ? "Mặt Trời" : "Sun") + "</text>" +
        '<text class="lab vel" x="' + (SX + U + 8) + '" y="' + (SY - 14) + '" text-anchor="start">' +
        '<tspan class="it">v</tspan></text>' +
        '<text class="lab" x="' + (SX + U / 2) + '" y="' + (SY + 14) + '" text-anchor="middle">' +
        '<tspan class="it">r</tspan><tspan class="sub" dy="0.35em">0</tspan></text>';
    },
  };
})());
