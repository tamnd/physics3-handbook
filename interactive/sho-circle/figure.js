/* M2, chapter 1, fig:sho-circle. The circle of reference: the point P turns on a circle of radius A at the angle
   omega0 t - phi, and its shadow Q on the x axis is at x = A cos(omega0 t - phi) (@eq:sho-solution). At P the
   velocity, of size A omega0 along the tangent, and the acceleration, of size A omega0^2 toward the centre, are drawn
   at 0.75 of their size for omega0 = 1 rad/s, as in the still picture figs/M2/m2-01-circle.py; under Q are their x
   parts (@eq:sho-velocity). (b) x(t) from 0 to 10 s: the part already drawn by the shadow in the accent, the rest
   dashed, and the curve of the start values in grey. At the start values (A = 2.0 cm, omega0 = 1.0 rad/s, phi = 0,
   t = 0.87 s) P is at 49.8 degrees, the 50 degrees of the still picture to the step of the time slider. */
phbFigure("sho-circle", (function () {
  var W = 340, H = 200;
  var CX = 86, CY = 98, PX = 22;                    // the centre of the circle and the pixels of one centimetre
  var X0 = 200, XS = 13, YS = 25, TOP = 2.75;       // the plot of x(t): 0 to 10 s, -2.75 to 2.75 cm
  var START = { A: 2, w: 1, phi: 0 };

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  // an arrow from (x1, y1) to (x2, y2) with a head of 6 px; nothing when it is shorter than 1.5 px
  function arrow(c, x1, y1, x2, y2) {
    var dx = x2 - x1, dy = y2 - y1, L = Math.sqrt(dx * dx + dy * dy);
    if (L < 1.5) return "";
    var ux = dx / L, uy = dy / L, h = Math.min(6, 0.6 * L), bx = x2 - h * ux, by = y2 - h * uy;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - 2.6 * uy) + "," + f(by + 2.6 * ux) + " " + f(bx + 2.6 * uy) + "," + f(by - 2.6 * ux) + '"/>';
  }
  function X(tt) { return X0 + XS * tt; }
  function Y(x) { return CY - YS * x; }
  function curve(c, A, w, phi, t1, t2) {
    var pts = [], n = Math.max(2, Math.ceil((t2 - t1) * 12)), k;
    for (k = 0; k <= n; k++) {
      var tt = t1 + (t2 - t1) * k / n;
      pts.push(f(X(tt)) + "," + f(Y(A * Math.cos(w * tt - phi * Math.PI / 180))));
    }
    return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>';
  }
  var IT = function (s) { return '<tspan class="it">' + s + "</tspan>"; };

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var th = v.w * v.t - v.phi * Math.PI / 180;
      var c = Math.cos(th), s = Math.sin(th);
      function z(q) { return Math.abs(q) < 1e-12 ? 0 : q; }     // no "-0.00" in the readout
      var x = z(v.A * c), xd = z(-v.A * v.w * s), xdd = z(-v.A * v.w * v.w * c);
      var say = Math.abs(s) < 1e-9 ? "turn" : Math.abs(c) < 1e-9 ? "middle" : x * xd < 0 ? "in" : "out";
      var deg = th * 180 / Math.PI;
      deg = deg - 360 * Math.floor(deg / 360);
      return { th: deg, x: x, xd: xd, xdd: xdd, T: 2 * Math.PI / v.w, xa: Math.abs(x), sp: Math.abs(xd),
               aa: Math.abs(xdd), say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var R = PX * v.A, th = m.th * Math.PI / 180, c = Math.cos(th), s = Math.sin(th);
      var Px = CX + R * c, Py = CY - R * s, Qx = Px;
      // (a) the axis, the circle, the radius to P and the angle at the centre
      out.push(ln("axis", 14, CY, 160, CY), tx("lab it", 166, CY + 4, "x"));
      out.push('<circle class="muted" cx="' + f(CX) + '" cy="' + f(CY) + '" r="' + f(R) + '"/>');
      out.push(ln("line", CX, CY, Px, Py));
      if (m.th > 0.5) {
        var r = 11;
        out.push('<path class="muted" d="M' + f(CX + r) + "," + f(CY) + " A" + r + "," + r + " 0 " +
          (m.th > 180 ? 1 : 0) + ",0 " + f(CX + r * c) + "," + f(CY - r * s) + '"/>');
      }
      out.push(ln("ref", Px, Py, Qx, CY));
      // the velocity and the acceleration of P, and their x parts under Q
      var vl = 0.75 * v.w * R, al = 0.75 * v.w * v.w * R;
      var vx = -vl * s, vy = -vl * c, ax = -al * c, ay = al * s;     // in SVG coordinates (y down)
      out.push(arrow("vel", Px, Py, Px + vx, Py + vy), arrow("force", Px, Py, Px + ax, Py + ay));
      // the x parts and the name Q go on the side of the axis away from P
      var side = s >= 0 ? 1 : -1, y1 = CY + 13 * side, y2 = CY + 27 * side;
      out.push(arrow("vel", Qx, y1, Qx + vx, y1), arrow("force", Qx, y2, Qx + ax, y2));
      // the names, each a box of about 10 by 12 px about its centre; a name takes the first of its places that is
      // clear of the names placed before it
      var taken = [];
      function clear(p) {
        return taken.every(function (q) { return Math.abs(p[0] - q[0]) > 11 || Math.abs(p[1] - q[1]) > 13; });
      }
      function put(c, places, s) {
        for (var i = 0; i < places.length; i++) {
          if (i === places.length - 1 || clear(places[i])) {
            taken.push(places[i]);
            return tx(c, places[i][0], places[i][1] + 4, s);
          }
        }
      }
      // each x part named beyond the head of its arrow, as in the still picture; beside Q when the arrow is short
      function tip(d, y) { return Math.abs(d) < 1.5 ? [Qx + 9, y] : [Qx + d + (d > 0 ? 9 : -9), y]; }
      out.push(put("lab it", [tip(vx, y1)], "ẋ"), put("lab it a", [tip(ax, y2)], "ẍ"));
      taken.push([Qx, CY + 41 * side]);
      // P out along its radius; near the axis, beside P on the side of the axis away from the x parts
      var lp = Math.abs(s) >= 0.3 ? [CX + (R + 10) * c, CY - (R + 10) * s] :
        [Px + 10 * (c > 0 ? 1 : -1), side > 0 ? CY - 8 : CY + 8];
      out.push(put("lab it", [lp], "P"));
      // v beyond the head of its arrow, or beside the arrow, outside the circle or inside it
      var ux = vl > 0 ? vx / vl : 0, uy = vl > 0 ? vy / vl : 0;
      if (vl >= 1.5) {
        out.push(put("lab it", [[Px + vx + 9 * ux, Py + vy + 9 * uy], [Px + 0.6 * vx + 9 * c, Py + 0.6 * vy - 9 * s],
          [Px + 0.6 * vx - 9 * c, Py + 0.6 * vy + 9 * s], [Px + vx + 9 * ux - 12, Py + vy + 9 * uy],
          [Px + vx + 9 * ux + 12, Py + vy + 9 * uy]], "v"));
      }
      // a beside the middle of its arrow, on one side or the other
      if (al >= 1.5) {
        out.push(put("lab it a", [[Px + 0.5 * ax - 9 * s, Py + 0.5 * ay - 9 * c],
          [Px + 0.5 * ax + 9 * s, Py + 0.5 * ay + 9 * c]], "a"));
      }
      out.push('<circle class="dot" cx="' + f(Px) + '" cy="' + f(Py) + '" r="2.6"/>');
      out.push('<circle class="dot-a" cx="' + f(Qx) + '" cy="' + f(CY) + '" r="2.8"/>');
      out.push(tx("lab it", Qx, CY + 41 * side + 4, "Q"));
      // A on the circle opposite P, or a quarter turn on when that is near the axis
      var ta = th + Math.PI;
      if (Math.abs(Math.sin(ta)) < 0.45) ta = th + Math.PI / 2;
      out.push(tx("lab it", CX + (R + 9) * Math.cos(ta), CY - (R + 9) * Math.sin(ta) + 4, "A"));
      out.push(tx("lab", 6, 193, IT("ω") + '<tspan class="sub" dy="3">0</tspan><tspan dy="-3">' + IT("t") +
        " − " + IT("φ") + " = " + t.num(m.th, 0) + "°</tspan>", "start"));
      // (b) x against t
      var k;
      for (k = -2; k <= 2; k++) {
        out.push(ln("grid", X0, Y(k), X(10.3), Y(k)), tx("num", X0 - 4, Y(k) + 3.5, t.num(k, 0).replace("-", "−"), "end"));
      }
      for (k = 2; k <= 10; k += 2) out.push(ln("grid", X(k), Y(TOP), X(k), Y(-TOP)), tx("num", X(k), Y(-TOP) + 13, String(k)));
      out.push(tx("num", X0, Y(-TOP) + 13, "0"));
      out.push(ln("axis", X0, Y(-TOP), X(10.3), Y(-TOP)), ln("axis", X0, Y(-TOP), X0, Y(TOP)));
      out.push(tx("lab", X0 + 4, 20, IT("x") + " (cm)", "start"));
      out.push(tx("lab", W - 4, H - 6, IT("t") + " (s)", "end"));
      var same = v.A === START.A && v.w === START.w && v.phi === START.phi;
      if (!same) out.push(curve("muted", START.A, START.w, START.phi, 0, 10));
      if (v.t < 10) out.push(curve("alt", v.A, v.w, v.phi, v.t, 10));
      if (v.t > 0) out.push(curve("path", v.A, v.w, v.phi, 0, v.t));
      out.push('<circle class="dot-a" cx="' + f(X(v.t)) + '" cy="' + f(Y(m.x)) + '" r="3.2"/>');
      return out.join("");
    },
  };
})());
