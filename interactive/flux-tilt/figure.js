/* E1, chapter 3, fig:gau-area-vector. A flat square patch, of half side 0.8, in a uniform field E along x. Its unit
   normal n = (cos theta, 0, sin theta) turns in the x-z plane, and the flux through it is Phi_E = E A cos theta. The
   camera, azimuth -62 and elevation 16 degrees, and the field arrows are those of the still picture,
   figs/E1/e1-03-area-vector.py, which is the state at theta = 40 degrees. The parts of the field lines on the far side
   of the plane of the patch are drawn before the patch, the near parts after it. Right, Phi_E/(EA) = cos theta, with
   the marks of the still picture, grey, and the live value, red. */
phbFigure("flux-tilt", (function () {
  var W = 420, H = 186, CX = 96, CY = 96, SC = 44, S = 0.8;
  var AZ = -62 * Math.PI / 180, EL = 16 * Math.PI / 180;
  var EYE = [Math.cos(EL) * Math.cos(AZ), Math.cos(EL) * Math.sin(AZ), Math.sin(EL)];
  var RT = norm([-EYE[1], EYE[0], 0]), UP = cross(EYE, RT);
  var GX0 = 238, GX1 = 400, GY0 = 30, GY1 = 152;          // the graph: theta 0..180 and Phi/(EA) 1.1..-1.1
  function GX(th) { return GX0 + (GX1 - GX0) * th / 180; }
  function GY(y) { return GY0 + (GY1 - GY0) * (1.1 - y) / 2.2; }

  function norm(a) { var n = Math.hypot(a[0], a[1], a[2]); return [a[0] / n, a[1] / n, a[2] / n]; }
  function cross(a, b) { return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]; }
  function dot(a, b) { return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]; }
  function P(p) { return [CX + SC * dot(p, RT), CY - SC * dot(p, UP)]; }
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function head(c, x1, y1, x2, y2) {
    var n = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / n, uy = (y2 - y1) / n, h = 6, w = 3, bx = x2 - ux * h,
      by = y2 - uy * h;
    return '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " + f(bx - uy * w) + "," +
      f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function seg3(c, a, b) { var p = P(a), q = P(b); return ln(c, p[0], p[1], q[0], q[1]); }
  function arrow3(c, a, b) {
    var p = P(a), q = P(b), n = Math.hypot(q[0] - p[0], q[1] - p[1]);
    return ln(c, p[0], p[1], q[0] - (q[0] - p[0]) * 5 / n, q[1] - (q[1] - p[1]) * 5 / n) + head(c, p[0], p[1], q[0], q[1]);
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function sub(s, i) { return '<tspan class="it">' + s + '</tspan><tspan class="sub" dy="3">' + i + '</tspan>'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = Math.cos(v.theta * Math.PI / 180);
      if (Math.abs(c) < 1e-12) c = 0;
      if (Math.abs(c - 0.5) < 1e-12) c = 0.5;
      if (Math.abs(c + 0.5) < 1e-12) c = -0.5;
      return { theta: v.theta, ratio: c, say: c > 0 ? "out" : (c < 0 ? "in" : "along") };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, th = v.theta * Math.PI / 180;
      var N = [Math.cos(th), 0, Math.sin(th)], U = [0, 1, 0], V = cross(N, U), near = dot(EYE, N) >= 0 ? 1 : -1;
      var lines = [[0, 0, 1.8]], far = [], front = [];
      [-0.5, 0.5].forEach(function (y) { [-0.45, 0.45].forEach(function (z) { lines.push([y, z, 1.7]); }); });
      // each field line along x meets the plane n.p = 0 at x = -z tan(theta); it is split there, and the part on the
      // far side of the plane is drawn before the patch
      lines.forEach(function (L) {
        var a = [-1.7, L[0], L[1]], b = [L[2], L[0], L[1]], da = dot(a, N), db = dot(b, N), x, c;
        if (da * db < 0) {
          c = [-L[1] * N[2] / N[0], L[0], L[1]];
          (da * near > 0 ? front : far).push(seg3("vel", a, c));
          (db * near > 0 ? front : far).push(arrow3("vel", c, b));
        } else (da * near + db * near >= 0 ? front : far).push(arrow3("vel", a, b));
      });
      var corners = [[-1, -1], [1, -1], [1, 1], [-1, 1]].map(function (q) {
        return [S * (q[0] * U[0] + q[1] * V[0]), S * (q[0] * U[1] + q[1] * V[1]), S * (q[0] * U[2] + q[1] * V[2])];
      });
      out.push.apply(out, far);
      out.push('<polygon class="soft" opacity="0.85" points="' + corners.map(function (p) {
        var q = P(p); return f(q[0]) + "," + f(q[1]);
      }).join(" ") + '"/>');
      out.push.apply(out, front);
      // the normal
      var e2 = P([1.8, 0, 0]);
      out.push(arrow3("force", [0, 0, 0], [1.25 * N[0], 0, 1.25 * N[2]]));
      out.push(tx("lab", e2[0] + 5, e2[1] + 4, '<tspan font-weight="700">E</tspan>', "start"));
      // n-hat beside the tip of the normal, 9 px to its left as seen along it
      var nt = P([1.25 * N[0], 0, 1.25 * N[2]]), o = P([0, 0, 0]), nx = nt[0] - o[0], ny = nt[1] - o[1],
        nn = Math.hypot(nx, ny);
      out.push(tx("lab a", nt[0] + 5 * nx / nn + 9 * ny / nn, nt[1] + 5 * ny / nn - 9 * nx / nn + 4,
        '<tspan font-weight="700">n̂</tspan>'));
      // the angle theta from the field to the normal, an arc of radius 0.4 in the x-z plane
      if (v.theta >= 8) {
        var arc = [];
        for (k = 0; k <= 24; k++) {
          var a = th * k / 24, q = P([0.4 * Math.cos(a), 0, 0.4 * Math.sin(a)]);
          arc.push(f(q[0]) + "," + f(q[1]));
        }
        out.push('<polyline class="axis" points="' + arc.join(" ") + '"/>');
        var lp = P([0.62 * Math.cos(th / 2), 0, 0.62 * Math.sin(th / 2)]);
        out.push(tx("lab", lp[0], lp[1] + 4, '<tspan class="it">θ</tspan>'));
      }
      // A beside the top corner of the patch, on the side away from its centre
      var top = corners.map(P).reduce(function (a, b) { return b[1] < a[1] ? b : a; });
      out.push(tx("lab a", top[0] + (top[0] < o[0] ? -5 : 5), top[1] - 3, '<tspan class="it">A</tspan>',
        top[0] < o[0] ? "end" : "start"));
      // the graph of Phi_E/(EA) = cos theta
      [30, 60, 90, 120, 150, 180].forEach(function (d) { out.push(ln("grid", GX(d), GY(1.1), GX(d), GY(-1.1))); });
      [-1, -0.5, 0.5, 1].forEach(function (y) { out.push(ln("grid", GX(0), GY(y), GX(180), GY(y))); });
      out.push(ln("muted", GX(0), GY(0), GX(180), GY(0)));
      out.push(ln("axis", GX(0), GY(-1.1), GX(180) + 8, GY(-1.1)), ln("axis", GX(0), GY(-1.1), GX(0), GY(1.1) - 8));
      [0, 30, 60, 90, 120, 150, 180].forEach(function (d) {
        out.push(ln("tick", GX(d), GY(-1.1), GX(d), GY(-1.1) - 3),
          tx("num", GX(d), GY(-1.1) + 12, d === 0 ? "0" : d + "°"));
      });
      [-1, -0.5, 0, 0.5, 1].forEach(function (y) {
        out.push(ln("tick", GX(0), GY(y), GX(0) + 3, GY(y)), tx("num", GX(0) - 4, GY(y) + 3.5, t.num(y, y % 1 ? 1 : 0).replace("-", "−"), "end"));
      });
      out.push(tx("lab", GX(180) + 11, GY(-1.1) + 4, '<tspan class="it">θ</tspan>', "start"));
      out.push(tx("lab", GX(0) + 4, GY(1.1) - 8, "Φ" + '<tspan class="sub it" dy="3">E</tspan><tspan dy="-3">/(</tspan>' +
        '<tspan class="it">EA</tspan>)', "start"));
      // the names of the two halves, where the curve is not: right of 90 degrees above zero, left of it below
      out.push(tx("lab", GX(178), GY(0.5) + 4, t.lang === "vi" ? "thông lượng ra" : "flux out", "end"));
      out.push(tx("lab", GX(5), GY(-0.5) + 4, t.lang === "vi" ? "thông lượng vào" : "flux in", "start"));
      var pts = [];
      for (k = 0; k <= 90; k++) pts.push(f(GX(2 * k)) + "," + f(GY(Math.cos(2 * k * Math.PI / 180))));
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      [0, 60, 90, 120, 180].forEach(function (d) { out.push(circ("dot", GX(d), GY(Math.cos(d * Math.PI / 180)), 2.2)); });
      out.push(ln("ref", GX(v.theta), GY(-1.1), GX(v.theta), GY(m.ratio)));
      out.push(circ("dot-a", GX(v.theta), GY(m.ratio), 3.6));
      return out.join("");
    },
  };
})());
