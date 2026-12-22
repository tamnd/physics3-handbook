/* B1, chapter 1, fig:kck-range. A football (m = 0.43 kg, d = 0.22 m, air of 1.2 kg/m^3) kicked from the ground, as
   figs/B1/b1-01-range.py. Panel (a): the range against the launch angle at the speed of the slider, with no air
   (dashed) and with quadratic drag for C_D = 0.25 (accent) and C_D = 0.5 (ink), and a dot at the best angle of each
   curve; a thin line marks the angle of the slider. The names of the curves stand in the top right part of (b). Panel (b): the two paths at that angle, with no air and with
   C_D = 0.25, drawn to the same scale across and up. The paths come from RK4 with a step of 5 ms, the landing point
   from a straight line through the last two steps; the best angle with drag from a grid of 1 degree and a parabola
   through its three best points, shown to the whole degree. Both axes of a panel grow with v^2/g. */
phbFigure("kck-range", (function () {
  var G = 9.81, M = 0.43, D = 0.22, RHO = 1.2, AREA = Math.PI * D * D / 4, RAD = Math.PI / 180, DT = 0.005;
  var CDS = [0.25, 0.5];
  var W = 360, H = 344, X0 = 44, X1 = 344, YT = 20, YB = 150, YT2 = 180, YB2 = 318;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '"' + (extra || "") + ' x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  function poly(c, pts, extra) {
    return '<polyline class="' + c + '"' + (extra || "") + ' fill="none" points="' + pts.join(" ") + '"/>';
  }
  var DASH = ' style="stroke-dasharray:4 3"';   // the curves with no air are dashed, as in the still picture

  // The path of a ball with the drag constant k = rho C_D A/(2m) (k = 0: no air), by RK4 with plain numbers.
  // Returns the range, and the points every 20 ms if keep is true.
  function fly(v0, th, k, keep) {
    var x = 0, z = 0, u = v0 * Math.cos(th * RAD), w = v0 * Math.sin(th * RAD), pts = keep ? [[0, 0]] : null, i = 0;
    var h = DT, h2 = DT / 2, s, a1, b1, a2, b2, a3, b3, a4, b4, u2, w2, u3, w3, u4, w4, nx, nz;
    for (;;) {
      s = Math.sqrt(u * u + w * w); a1 = -k * s * u; b1 = -G - k * s * w;
      u2 = u + h2 * a1; w2 = w + h2 * b1; s = Math.sqrt(u2 * u2 + w2 * w2); a2 = -k * s * u2; b2 = -G - k * s * w2;
      u3 = u + h2 * a2; w3 = w + h2 * b2; s = Math.sqrt(u3 * u3 + w3 * w3); a3 = -k * s * u3; b3 = -G - k * s * w3;
      u4 = u + h * a3; w4 = w + h * b3; s = Math.sqrt(u4 * u4 + w4 * w4); a4 = -k * s * u4; b4 = -G - k * s * w4;
      nx = x + h / 6 * (u + 2 * u2 + 2 * u3 + u4); nz = z + h / 6 * (w + 2 * w2 + 2 * w3 + w4);
      u += h / 6 * (a1 + 2 * a2 + 2 * a3 + a4); w += h / 6 * (b1 + 2 * b2 + 2 * b3 + b4);
      i++;
      if (nz < 0 && i > 1) {
        var r = x + z / (z - nz) * (nx - x);
        if (keep) pts.push([r, 0]);
        return { r: r, pts: pts };
      }
      x = nx; z = nz;
      if (keep && i % 4 === 0) pts.push([x, z]);
    }
  }
  function kd(cd) { return RHO * cd * AREA / (2 * M); }
  function best(v0, k) {   // a grid of 1 degree, then a parabola through the three best points
    var a, ba = 30, br = -1, r;
    for (a = 25; a <= 46; a++) { r = fly(v0, a, k).r; if (r > br) { br = r; ba = a; } }
    var rm = fly(v0, ba - 1, k).r, rp = fly(v0, ba + 1, k).r, den = rm - 2 * br + rp;
    var da = den < 0 ? 0.5 * (rm - rp) / den : 0;
    return { a: ba + da, r: br + 0.25 * (rp - rm) * da };
  }
  function scale(v0) {   // the top of the range axis and the step of its ticks
    var top = Math.ceil((v0 * v0 / G + 3) / 10) * 10;
    return { top: top, step: top <= 40 ? 10 : top <= 80 ? 20 : 40 };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k1 = kd(0.25), k2 = kd(0.5), b = best(v.v, k1);
      var r0 = v.v * v.v * Math.sin(2 * v.th * RAD) / G, r1 = fly(v.v, v.th, k1).r, r2 = fly(v.v, v.th, k2).r;
      var say = Math.abs(v.th - b.a) < 1 ? "near" : v.th < b.a ? "below" : "above";
      return { r0: r0, r1: r1, r2: r2, b1: b.a, rb1: b.r, cut: 100 * (1 - r1 / r0), cutr: Math.round(100 * (1 - r1 / r0)),
        b1r: Math.round(b.a), say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, a, p;
      var vi = t.lang === "vi", sc = scale(v.v), top = sc.top;
      function PX(a) { return X0 + (X1 - X0) * a / 90; }
      function PY(r) { return YB - (YB - YT) * r / top; }
      var KX = (X1 - X0) / top;           // px for each metre in panel (b), across and up
      function QX(x) { return X0 + KX * x; }
      function QY(z) { return YB2 - KX * z; }
      // (a) the axes
      for (k = 0; k <= top + 1e-9; k += sc.step) {
        if (k > 0) out.push(ln("grid", X0, PY(k), X1, PY(k)));
        out.push(tx("num", X0 - 4, PY(k) + 3.5, String(k), "end"));
      }
      for (k = 0; k <= 90; k += 15) out.push(ln("tick", PX(k), YB, PX(k), YB + 3), tx("num", PX(k), YB + 13, String(k)));
      out.push(ln("axis", X0, YB, X1, YB), ln("axis", X0, YB, X0, YT - 6));
      out.push(tx("lab", X0 + 4, YT - 6, '<tspan class="it">R</tspan> (m)', "start"));
      out.push(tx("lab", X1, YB + 25, '<tspan class="it">θ</tspan> (°)', "end"));
      out.push(tx("lab", 10, YT - 6, "(a)", "start"));
      // (a) the three curves, their best angles and their names
      var cls = ["alt", "path", "line"], ks = [0, kd(0.25), kd(0.5)];
      var names = [vi ? "không có không khí" : "no air", '<tspan class="it">C</tspan><tspan class="sub" dy="3">D</tspan><tspan dy="-3"> = ' + t.num(0.25, 2) + "</tspan>",
        '<tspan class="it">C</tspan><tspan class="sub" dy="3">D</tspan><tspan dy="-3"> = ' + t.num(0.5, 1) + "</tspan>"];
      out.push(ln("muted", PX(v.th), YT, PX(v.th), YB));
      for (k = 0; k < 3; k++) {
        var pts = [];
        for (a = 1; a <= 89.001; a += 2) {
          var r = k === 0 ? v.v * v.v * Math.sin(2 * a * RAD) / G : fly(v.v, a, ks[k]).r;
          pts.push(f(PX(a)) + "," + f(PY(r)));
        }
        out.push(poly(cls[k], pts, k === 0 ? DASH : ""));
        var b = k === 0 ? { a: 45, r: v.v * v.v / G } : k === 1 ? { a: m.b1, r: m.rb1 } : best(v.v, ks[2]);
        out.push(circ(k === 1 ? "dot-a" : "dot", PX(b.a), PY(b.r), 2.8));
      }
      // (b) the axes, to one scale across and up
      var zt = (YB2 - YT2) / KX, zs = sc.step / 2;
      for (k = 0; k <= top + 1e-9; k += sc.step) out.push(ln("tick", QX(k), YB2, QX(k), YB2 + 3), tx("num", QX(k), YB2 + 13, String(k)));
      for (k = zs; k <= zt + 1e-9; k += zs) out.push(ln("grid", X0, QY(k), X1, QY(k)));
      for (k = 0; k <= zt + 1e-9; k += zs) out.push(tx("num", X0 - 4, QY(k) + 3.5, String(k), "end"));
      out.push(ln("axis", X0, YB2, X1, YB2), ln("axis", X0, YB2, X0, YT2 - 6));
      out.push(tx("lab", X0 + 4, YT2 - 6, '<tspan class="it">z</tspan> (m)', "start"));
      out.push(tx("lab", X1, YB2 + 24, '<tspan class="it">x</tspan> (m)', "end"));
      out.push(tx("lab", 10, YT2 - 6, "(b)", "start"));
      // the names of the curves, for both panels, in the top right part of (b), clear of the paths
      for (k = 0; k < 3; k++) {
        var ly = YT2 + 10 + 13 * k;
        out.push(ln(cls[k], 192, ly - 3.5, 210, ly - 3.5, k === 0 ? DASH : ""),
          tx(k === 1 ? "lab a" : "lab", 215, ly, names[k], "start"));
      }
      // (b) the two paths and their ranges
      var p0 = [], th = v.th * RAD, n = 60, tf = 2 * v.v * Math.sin(th) / G;
      for (k = 0; k <= n; k++) {
        var tt = tf * k / n;
        p0.push(f(QX(v.v * Math.cos(th) * tt)) + "," + f(QY(v.v * Math.sin(th) * tt - G * tt * tt / 2)));
      }
      out.push(poly("alt", p0, DASH));
      p = fly(v.v, v.th, kd(0.25), true).pts.map(function (q) { return f(QX(q[0])) + "," + f(QY(q[1])); });
      out.push(poly("path", p));
      out.push(circ("dot", QX(m.r0), YB2, 2.8), circ("dot-a", QX(m.r1), YB2, 2.8));
      // the ranges low beside their dots: right of the path with no air, and left of the path with drag, under
      // the steep end of that path
      var r0in = QX(m.r0) + 45 < W;     // near the right edge, the name goes left of the dot, clear of the path
      out.push(tx("lab", QX(m.r0) + (r0in ? 5 : -12), YB2 - 3, t.num(m.r0, 1) + " m", r0in ? "start" : "end"));
      // below 36 degrees that end is flat, so the name goes above the top of the path with no air
      if (v.th >= 36) out.push(tx("lab a", QX(m.r1) - 9, YB2 - 3, t.num(m.r1, 1) + " m", "end"));
      else out.push(tx("lab a", QX(m.r1), QY(Math.pow(v.v * Math.sin(th), 2) / (2 * G)) - 6, t.num(m.r1, 1) + " m", "end"));
      return out.join("");
    },
  };
})());
