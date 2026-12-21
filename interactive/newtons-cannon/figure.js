/* M1, chapter 11, fig:newtons-cannon. The Earth (R = 1), the mountain with its top at 1.25 R and the paths of
   figs/M1/m1-11-newtons-cannon.py: the function kepler_path of figs/M1/_m1_11.py (velocity Verlet with GM = 1,
   dt = 2e-3, stopped at the ground, at r = 5 or after one turn) for the five speeds of the still picture, thin, and
   for the reader's speed k v_c, in colour, with the launch velocity at the top. The readout gives the turning points
   of the ellipse, 1.25 R and 1.25 R k^2/(2 - k^2). */
phbFigure("newtons-cannon", (function () {
  var R0 = 1.25, VC = Math.sqrt(1.0 / R0), SPEEDS = [0.6, 0.8, 1.0, 1.1, 1.5];
  var W = 360, H = 246, S = 60, X0 = -2.6, Y1 = 1.9;            // the view of the still picture, S px for R
  function X(x) { return (x - X0) * S; }
  function Y(y) { return (Y1 - y) * S; }

  // kepler_path(r0, v0, R=1, tmax=60, dt=2e-3, stop=5) of _m1_11.py
  function kepler(r0, v0) {
    var dt = 2e-3, x = 0, y = r0, vx = v0, vy = 0, t = 0, turned = 0, d;
    function acc(x, y) { var d3 = Math.pow(Math.hypot(x, y), 3); return [-x / d3, -y / d3]; }
    var a = acc(x, y), pts = [[x, y]], prev = Math.atan2(y, x);
    while (t < 60.0) {
      vx += 0.5 * dt * a[0]; vy += 0.5 * dt * a[1];
      x += dt * vx; y += dt * vy;
      a = acc(x, y);
      vx += 0.5 * dt * a[0]; vy += 0.5 * dt * a[1];
      t += dt;
      var ang = Math.atan2(y, x), da = ang - prev;
      da = ((da + Math.PI) % (2 * Math.PI) + 2 * Math.PI) % (2 * Math.PI) - Math.PI;
      turned += da; prev = ang;
      d = Math.hypot(x, y);
      if (d < 1.0) {                      // put the last point on the surface
        var p = pts[pts.length - 1], dp = Math.hypot(p[0], p[1]), s = (dp - 1.0) / (dp - d);
        pts.push([p[0] + s * (x - p[0]), p[1] + s * (y - p[1])]);
        break;
      }
      pts.push([x, y]);
      if (d > 5.0 || Math.abs(turned) >= 2 * Math.PI) break;
    }
    return pts;
  }

  function f(x) { return Number(x).toFixed(2); }
  function svgpath(c, pts, extra) {
    var out = [];
    for (var i = 0; i < pts.length; i += 6) out.push(f(X(pts[i][0])) + " " + f(Y(pts[i][1])));
    var q = pts[pts.length - 1];
    out.push(f(X(q[0])) + " " + f(Y(q[1])));
    return '<path class="' + c + '" d="M' + out.join(" L") + '"' + (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200a</tspan>'; }
  var STILL = SPEEDS.map(function (k) { return svgpath("muted", kepler(R0, k * VC)); }).join("");

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = v.k, k2 = k * k;
      if (k2 >= 2) return { k: k, rmin: R0, rmax: null, say: "escapes" };
      var other = R0 * k2 / (2 - k2);              // the other turning point of the ellipse
      var rmin = Math.min(R0, other), rmax = Math.max(R0, other);
      return { k: k, rmin: rmin, rmax: rmax,
        say: rmin < 1 ? "hits" : Math.abs(k - 1) < 1e-9 ? "circle" : k < 1 ? "misses" : "ellipse" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push('<circle class="ground" cx="' + f(X(0)) + '" cy="' + f(Y(0)) + '" r="' + S + '"/>');
      out.push('<polygon class="ground" points="' + [[-0.18, 0.984], [0, R0], [0.18, 0.984]].map(function (p) {
        return f(X(p[0])) + "," + f(Y(p[1]));
      }).join(" ") + '"/>');
      out.push(STILL, svgpath("path", kepler(R0, v.k * VC)));
      // the launch velocity at the top and the cannon ball
      var x0 = X(0), y0 = Y(R0), len = 34 * v.k;
      out.push('<line class="vel" x1="' + f(x0) + '" y1="' + f(y0) + '" x2="' + f(x0 + len - 6) + '" y2="' + f(y0) + '"/>',
        '<polygon class="vel head" points="' + f(x0 + len) + "," + f(y0) + " " + f(x0 + len - 7) + "," + f(y0 - 3.5) +
        " " + f(x0 + len - 7) + "," + f(y0 + 3.5) + '"/>');
      out.push('<circle class="dot" cx="' + f(x0) + '" cy="' + f(y0) + '" r="3"/>');
      out.push(tx("lab", x0 + 4, y0 - 9, it("v") + " = " + t.num(v.k, 2) + "\u2009" + it("v") + sub("c"), "start"));
      out.push(tx("num", X(-0.1), Y(1.45), vi ? "ngọn núi" : "mountain", "end"));
      if (m.say === "ellipse" && m.rmax < 2.2) {
        out.push('<circle class="dot-a" cx="' + f(X(0)) + '" cy="' + f(Y(-m.rmax)) + '" r="3"/>');
        out.push(tx("lab a", X(0) + 7, Y(-m.rmax) + 13, it("r") + sub("max"), "start"));
      }
      out.push(tx("num", W - 6, 14, (vi ? "đường mảnh: 0,6; 0,8; 1; 1,1; 1,5 " : "thin paths: 0.6, 0.8, 1, 1.1, 1.5 ") +
        it("v") + sub("c"), "end"));
      return out.join("");
    },
  };
})());
