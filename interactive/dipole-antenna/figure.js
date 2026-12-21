/* E1, chapter 13, fig:emw-dipole-lines. The lines of E of a short dipole antenna along z, p(t) = p0 cos(wt), as the
   curves psi = const of psi = sin^2(theta) [cos(wt - kr)/(kr) - sin(wt - kr)], with k = 2 pi (lengths in
   wavelengths), as in figs/E1/e1-13-dipole-lines.py: the levels +-0.2, +-0.5, +-0.8, found by marching squares on a
   grid of 260 cells across, as contour() of the physics kit does; lines shorter than 0.6 are left out, and so is the
   region r < 0.25. Red: the centre of one closed loop on each side, the point of the axis z = 0 between 1 + t/T and
   1.5 + t/T wavelengths where |psi| is largest. It moves out by t/T of a wavelength. At t = 0 it is the still
   picture. */
phbFigure("dipole-antenna", (function () {
  var K = 2 * Math.PI, RMIN = 0.25, LEVELS = [-0.8, -0.5, -0.2, 0.2, 0.5, 0.8], XR = 3.0, ZR = 1.55;
  var NX = 260, NZ = Math.round(260 * ZR / XR), S = 72, PAD = 6, W = 2 * XR * S + 2 * PAD, H = 2 * ZR * S + 2 * PAD;
  var cache = { wt: null, lines: null };

  function f(x) { return Number(x).toFixed(2); }
  function X(x) { return PAD + (x + XR) * S; }
  function Y(z) { return PAD + (ZR - z) * S; }
  function psi(x, z, wt) {
    var r = Math.hypot(x, z);
    if (r < RMIN) return NaN;
    var s2 = (x / r) * (x / r);
    return s2 * (Math.cos(wt - K * r) / (K * r) - Math.sin(wt - K * r));
  }
  // contour() of the kit: marching squares, a saddle joined by the sign of the centre, segments joined into lines
  function contour(G, lev) {
    var segs = [], i, j, k, dx = 2 * XR / NX, dz = 2 * ZR / NZ;
    for (j = 0; j < NZ; j++) {
      for (i = 0; i < NX; i++) {
        var v = [G[j][i] - lev, G[j][i + 1] - lev, G[j + 1][i + 1] - lev, G[j + 1][i] - lev];
        if (!v.every(isFinite)) continue;
        var x0 = -XR + i * dx, z0 = -ZR + j * dz, ps = [[x0, z0], [x0 + dx, z0], [x0 + dx, z0 + dz], [x0, z0 + dz]];
        var hits = [];
        for (k = 0; k < 4; k++) {
          var a = v[k], b = v[(k + 1) % 4], pa = ps[k], pb = ps[(k + 1) % 4];
          if ((a < 0) !== (b < 0)) { var t = a / (a - b); hits.push([pa[0] + t * (pb[0] - pa[0]), pa[1] + t * (pb[1] - pa[1])]); }
        }
        if (hits.length === 2) {
          if (Math.hypot(hits[0][0] - hits[1][0], hits[0][1] - hits[1][1]) > 1e-12) segs.push([hits[0], hits[1]]);
        } else if (hits.length === 4) {
          var centre = (v[0] + v[1] + v[2] + v[3]) / 4;
          if ((centre < 0) === (v[0] < 0)) segs.push([hits[0], hits[1]], [hits[2], hits[3]]);
          else segs.push([hits[0], hits[3]], [hits[1], hits[2]]);
        }
      }
    }
    return join(segs);
  }
  function join(segs) {
    function key(p) { return p[0].toFixed(9) + "," + p[1].toFixed(9); }
    var ends = {}, used = [], out = [];
    segs.forEach(function (s, k) {
      [key(s[0]), key(s[1])].forEach(function (q) { (ends[q] = ends[q] || []).push(k); });
    });
    segs.forEach(function (s, k) {
      if (used[k]) return;
      used[k] = true;
      var line = [s[0], s[1]];
      [false, true].forEach(function (front) {
        for (;;) {
          var p = front ? line[0] : line[line.length - 1], cand = ends[key(p)] || [], nxt = null;
          for (var c = 0; c < cand.length; c++) if (!used[cand[c]]) { nxt = cand[c]; break; }
          if (nxt === null) break;
          used[nxt] = true;
          var q = key(segs[nxt][0]) === key(p) ? segs[nxt][1] : segs[nxt][0];
          if (front) line.unshift(q); else line.push(q);
        }
      });
      out.push(line);
    });
    return out;
  }
  function length(line) {
    var s = 0;
    for (var k = 1; k < line.length; k++) s += Math.hypot(line[k][0] - line[k - 1][0], line[k][1] - line[k - 1][1]);
    return s;
  }
  function lines(wt) {
    if (cache.wt === wt) return cache.lines;
    var G = [], i, j, out = [];
    for (j = 0; j <= NZ; j++) {
      G.push([]);
      for (i = 0; i <= NX; i++) G[j].push(psi(-XR + 2 * XR * i / NX, -ZR + 2 * ZR * j / NZ, wt));
    }
    LEVELS.forEach(function (l) {
      contour(G, l).forEach(function (c) { if (length(c) > 0.6) out.push(c); });
    });
    cache = { wt: wt, lines: out };
    return out;
  }
  // the centre of the marked loop: the largest |psi| on the axis between 1 + t/T and 1.5 + t/T wavelengths
  function centre(wt, t) {
    var best = 0, xb = 1 + t;
    for (var n = 0; n <= 400; n++) {
      var x = 1 + t + 0.5 * n / 400, a = Math.abs(psi(x, 0, wt));
      if (a > best) { best = a; xb = x; }
    }
    return xb;
  }

  return {
    view: "0 0 " + f(W) + " " + f(H),
    model: function (v) {
      var p = Math.cos(2 * Math.PI * v.t);
      if (Math.abs(p) < 1e-9) p = 0;
      return { p: p, d: v.t, say: p > 0 ? "up" : (p < 0 ? "down" : "zero") };
    },
    draw: function (v, m, t) {
      var wt = 2 * Math.PI * v.t, out = ['<rect class="bg" x="0" y="0" width="' + f(W) + '" height="' + f(H) + '"/>'];
      [1, 2].forEach(function (r) {
        out.push('<circle class="muted" cx="' + f(X(0)) + '" cy="' + f(Y(0)) + '" r="' + f(r * S) + '"/>');
      });
      lines(wt).forEach(function (c) {
        out.push('<polyline class="line" points="' + c.map(function (q) { return f(X(q[0])) + "," + f(Y(q[1])); })
          .join(" ") + '"/>');
      });
      var xc = centre(wt, v.t);
      [-1, 1].forEach(function (s) {
        out.push('<circle class="dot-a" cx="' + f(X(s * xc)) + '" cy="' + f(Y(0)) + '" r="3.2"/>');
      });
      [[1, "λ"], [2, "2λ"]].forEach(function (q) {
        out.push('<text class="lab it" x="' + f(X(q[0] * Math.cos(0.6)) + 3) + '" y="' + f(Y(q[0] * Math.sin(0.6)) - 3) +
          '">' + q[1] + "</text>");
      });
      out.push('<rect class="fill-ink" x="' + f(X(0) - 1.5) + '" y="' + f(Y(0.22)) + '" width="3" height="' +
        f(0.44 * S) + '"/>');
      if (m.p !== 0) {
        var top = m.p > 0 ? "+" : "−", bot = m.p > 0 ? "−" : "+";
        out.push('<text class="lab" x="' + f(X(0)) + '" y="' + f(Y(0.22) - 4) + '" text-anchor="middle">' + top + "</text>");
        out.push('<text class="lab" x="' + f(X(0)) + '" y="' + f(Y(-0.22) + 12) + '" text-anchor="middle">' + bot + "</text>");
      }
      return out.join("");
    },
  };
})());
