/* F4, chapter 13, fig:var-times. A race against the cycloid. The track of the reader runs from the start (0, 0) to
   the end X = 2.0 m along and H = 1.0 m down, with the depth y measured downward: y = H (x/X)^p + a x (X - x). For
   p = 1 it is the parabola of fig:var-trials; for p < 1 it starts steeper, straight down when p is small. The time of
   a bead that slides from rest is the sum of ds/v with v = sqrt(2 g y), g = 9.81 m/s^2, taken in the variable u with
   x = X u^(4/p), so that the sum has no infinite step at the start (the midpoint rule on 2000 steps). The cycloid
   through the end takes phi sqrt(R/g) = 0.80556 s, with phi = 3.50837 and R = 0.51720 m.
   Left, both tracks to one scale, 80 px per metre, the cycloid in the accent, with the two beads at the moment the
   bead on the cycloid arrives. Right, how far along each bead has come against the time, 140 px per second and 70 px
   per metre. At the start, p = 1 and a = 0.5, the track is the best parabola of section 1, 0.830 s. */
phbFigure("var-race", (function () {
  var W = 420, H = 230, X0 = 24, Y0 = 34, S = 80, TX = 260, TY = 190, ST = 140, SX = 70, N = 2000;
  var G = 9.81, XE = 2.0, HE = 1.0;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function arrow(c, head, x1, y1, x2, y2) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1));
    if (n < 0.5) return "";
    var ux = (x2 - x1) / n, uy = (y2 - y1) / n, h = Math.min(6, n), w = 3.2, bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + head + '" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function poly(c, pts) {
    return '<polyline class="' + c + '" points="' + pts.map(function (p) { return f(p[0]) + "," + f(p[1]); })
      .join(" ") + '"/>';
  }
  // the cycloid from the start through the end: (phi - sin phi)/(1 - cos phi) = X/H, by halving
  var lo = 1e-6, hi = 2 * Math.PI - 1e-6, k;
  for (k = 0; k < 100; k++) {
    var mid = 0.5 * (lo + hi);
    if ((mid - Math.sin(mid)) / (1 - Math.cos(mid)) < XE / HE) lo = mid; else hi = mid;
  }
  var PHI = 0.5 * (lo + hi), R = HE / (1 - Math.cos(PHI)), TC = PHI * Math.sqrt(R / G);
  function clamp(v) {
    return [Math.max(0.4, Math.min(1, Number(v.p))), Math.max(0, Math.min(1, Number(v.a)))];
  }
  // the track of p and a: the points x, y and the time t at the ends of the steps of u
  function race(p, a) {
    var q = 4 / p, xs = [0], ys = [0], ts = [0], t = 0, j, u, x, dx, y, yp;
    for (j = 0; j < N; j++) {
      u = (j + 0.5) / N;
      x = XE * Math.pow(u, q);
      dx = XE * q * Math.pow(u, q - 1);
      y = HE * Math.pow(x / XE, p) + a * x * (XE - x);
      yp = p * HE / XE * Math.pow(x / XE, p - 1) + a * (XE - 2 * x);
      t += Math.sqrt((1 + yp * yp) / (2 * G * y)) * dx / N;
      u = (j + 1) / N;
      x = XE * Math.pow(u, q);
      xs.push(x); ys.push(HE * Math.pow(x / XE, p) + a * x * (XE - x)); ts.push(t);
    }
    return { x: xs, y: ys, t: ts, T: t };
  }
  // the point of the track reached at the time t
  function at(r, t) {
    var j = 1;
    while (j < r.t.length - 1 && r.t[j] < t) j++;
    var s = Math.max(0, Math.min(1, (t - r.t[j - 1]) / (r.t[j] - r.t[j - 1])));
    return [r.x[j - 1] + s * (r.x[j] - r.x[j - 1]), r.y[j - 1] + s * (r.y[j] - r.y[j - 1])];
  }
  var IT = function (s) { return '<tspan class="it">' + s + "</tspan>"; };

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = clamp(v), r = race(c[0], c[1]), lag = 1000 * (r.T - TC);
      return { time: r.T, lag: lag, say: lag < 2 ? "close" : "behind" };
    },
    draw: function (v, m, tr) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var c = clamp(v), r = race(c[0], c[1]), j, ph, cyc = [], cxt = [], mine = [], mxt = [];
      for (j = 0; j <= 100; j++) {
        ph = PHI * j / 100;
        cyc.push([X0 + S * R * (ph - Math.sin(ph)), Y0 + S * R * (1 - Math.cos(ph))]);
        cxt.push([TX + ST * ph * Math.sqrt(R / G), TY - SX * R * (ph - Math.sin(ph))]);
      }
      for (j = 0; j <= N; j += 10) {
        mine.push([X0 + S * r.x[j], Y0 + S * r.y[j]]);
        mxt.push([TX + ST * r.t[j], TY - SX * r.x[j]]);
      }
      // the two tracks and the beads when the bead on the cycloid arrives
      out.push(ln("ref", X0 - 6, Y0, X0 + S * XE + 6, Y0));
      out.push(poly("line", mine), poly("path", cyc));
      var b = at(r, TC);
      out.push('<circle class="dot" cx="' + f(X0) + '" cy="' + f(Y0) + '" r="2.5"/>');
      out.push('<circle class="ball" cx="' + f(X0 + S * b[0]) + '" cy="' + f(Y0 + S * b[1]) + '" r="4.5"/>');
      out.push('<circle class="dot-a" cx="' + f(X0 + S * XE) + '" cy="' + f(Y0 + S * HE) + '" r="4.5"/>');
      out.push(tx("num", X0 + S * XE / 2, Y0 - 10, IT("t") + " = " + tr.num(TC, 3) + " s"));
      // how far along against the time
      out.push(arrow("axis", "fill-ink head", TX, TY, TX + ST * 1.1, TY));
      out.push(arrow("axis", "fill-ink head", TX, TY, TX, TY - SX * 2.35));
      [0.5, 1].forEach(function (t) {
        out.push(ln("tick", TX + ST * t, TY - 3, TX + ST * t, TY + 3));
        out.push(tx("num", TX + ST * t, TY + 14, tr.num(t, t === 1 ? 0 : 1)));
      });
      [1, 2].forEach(function (x) {
        out.push(ln("tick", TX - 3, TY - SX * x, TX + 3, TY - SX * x));
        out.push(tx("num", TX - 6, TY - SX * x + 3.5, tr.num(x, 0), "end"));
      });
      out.push(tx("num", TX - 6, TY + 14, "0", "end"));
      out.push(tx("lab", TX + ST * 0.55, TY + 30, IT("t") + " (s)"));
      out.push(tx("lab", TX + 7, TY - SX * 2.35 + 8, IT("x") + " (m)", "start"));
      out.push(ln("ref", TX + ST * TC, TY, TX + ST * TC, TY - SX * XE));
      out.push(poly("line", mxt), poly("path", cxt));
      out.push('<circle class="ball" cx="' + f(TX + ST * TC) + '" cy="' + f(TY - SX * b[0]) + '" r="3.5"/>');
      out.push('<circle class="dot-a" cx="' + f(TX + ST * TC) + '" cy="' + f(TY - SX * XE) + '" r="3.5"/>');
      return out.join("");
    },
  };
})());
