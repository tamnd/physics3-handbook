/* M1, chapter 13, fig:foucault-path. The Foucault pendulum of the Pantheon (L = 67 m, g = 9.81 m/s^2, let go from rest
   3 m east of the centre) at the latitude lambda that the reader sets, as figs/M1/m1-13-foucault-path.py and the
   simulation sims/M1/foucault. (a) The path over 8 periods with the rotation of the Earth made 200 times larger, from
   the exact solution Exact() of sims/M1/foucault/foucault.go, which the simulation checks its RK4 run against:
   z = x + i y = exp(-i Wz t) (A cos(w t) + i (Wz A/w) sin(w t)), with Wz = 200 Omega sin(lambda),
   w = sqrt(w0^2 + Wz^2) and Omega = 2 pi/86164.1 s; 23 px for a metre. (b) The angle of the plane of the swing over
   24 h with the true rotation: the line of the rate 15.04 sin(lambda) degrees an hour, between the pole (dashed) and the
   equator. The start value 48.85 degrees is Paris, the still picture. */
phbFigure("foucault-pendulum", (function () {
  var W = 420, H = 222, LEN = 67, G = 9.81, AMP = 3, FAC = 200, OM = 2 * Math.PI / 86164.1;
  var W0 = Math.sqrt(G / LEN), T0 = 2 * Math.PI / W0, POLE = OM * 180 / Math.PI * 3600;
  var CX = 96, CY = 100, S = 23;                                 // (a): the centre, px for a metre
  var L = 236, R = 404, T = 22, B = 178;                         // (b): t from 0 to 24 h, the angle from 0 to 380 degrees
  function X(h) { return L + (R - L) * h / 24; }
  function Y(a) { return B - (B - T) * a / 380; }
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function arrow(x1, y1, x2, y2) {
    var d = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / d, uy = (y2 - y1) / d, bx = x2 - 6 * ux, by = y2 - 6 * uy;
    return ln("vel", x1, y1, bx, by) + '<polygon class="vel head" points="' + f(x2) + "," + f(y2) + " " + f(bx - 3 * uy) +
      "," + f(by + 3 * ux) + " " + f(bx + 3 * uy) + "," + f(by - 3 * ux) + '"/>';
  }
  function exact(wz, t) {
    var w = Math.hypot(W0, wz), ux = AMP * Math.cos(w * t), uy = wz * AMP / w * Math.sin(w * t);
    var c = Math.cos(wz * t), s = -Math.sin(wz * t);
    return [c * ux - s * uy, s * ux + c * uy];
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var rate = POLE * Math.sin(v.lat * Math.PI / 180);
      return { lat: v.lat, rate: rate, turn: rate > 0 ? 360 / rate : null, period: T0, pole: POLE,
        per: rate * T0 / 3600, say: v.lat === 0 ? "equator" : "turns" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i;
      // (a) the path, with the rotation 200 times larger
      var wz = FAC * OM * Math.sin(v.lat * Math.PI / 180), pts = [];
      out.push('<circle class="ref" cx="' + CX + '" cy="' + CY + '" r="' + S * AMP + '"/>');
      for (i = 0; i <= 1600; i++) {
        var p = exact(wz, 8 * T0 * i / 1600);
        pts.push(f(CX + S * p[0]) + "," + f(CY - S * p[1]));
      }
      out.push('<polyline class="line" points="' + pts.join(" ") + '"/>');
      out.push('<circle class="dot-a" cx="' + f(CX + S * AMP) + '" cy="' + CY + '" r="3"/>');
      var ox = CX - S * (AMP + 0.2), oy = CY + S * (AMP - 0.2);
      out.push(arrow(ox, oy, ox + 0.8 * S, oy), arrow(ox, oy, ox, oy - 0.8 * S));
      out.push(tx("num", ox + 0.8 * S + 3, oy + 3.5, vi ? "Đ" : "E", "start"), tx("num", ox, oy - 0.8 * S - 4, vi ? "B" : "N"));
      out.push(tx("num", 4, H - 6, vi ? "(a) 8 chu kì, sự quay lớn gấp 200 lần" : "(a) 8 periods, the rotation 200 times larger",
        "start"));
      // (b) the angle of the plane over 24 h
      [0, 6, 12, 18, 24].forEach(function (h) {
        out.push(ln("grid", X(h), T, X(h), B), ln("tick", X(h), B, X(h), B + 3), tx("num", X(h), B + 13, String(h)));
      });
      [0, 90, 180, 270, 360].forEach(function (a) {
        out.push(ln("grid", L, Y(a), R, Y(a)), ln("tick", L - 3, Y(a), L, Y(a)), tx("num", L - 5, Y(a) + 3.5, String(a), "end"));
      });
      out.push(ln("axis", L, B, R + 4, B), ln("axis", L, B, L, T - 6));
      out.push(tx("lab", R, B + 26, it("t") + " (h)", "end"), tx("lab", L + 5, T - 8, it("\u03b1") + " (°)", "start"));
      out.push(ln("alt", X(0), Y(0), X(24), Y(24 * POLE)), ln("alt", X(0), Y(0), X(24), Y(0)));
      out.push(tx("num", X(16) - 4, Y(16 * POLE) - 5, vi ? "cực" : "pole", "end"));
      out.push(tx("num", X(22), Y(0) - 5, vi ? "xích đạo" : "equator"));
      out.push(ln("path", X(0), Y(0), X(24), Y(24 * m.rate)));
      var name = Math.abs(v.lat - 48.85) < 1e-9 ? "Paris" : Math.abs(v.lat - 21.03) < 1e-9 ? (vi ? "Hà Nội" : "Hanoi")
        : it("\u03bb") + " = " + t.num(v.lat, 2) + "°";
      // the name off the lines: above the line at t = 11 h when it is low, above its right end in the middle, and
      // under it at t = 16 h from 30 degrees, where the line of the pole comes close above
      if (v.lat < 15) {
        out.push(tx("lab a", X(11), Y(11 * m.rate) - 7, name, "end"));
      } else if (v.lat < 30) {
        out.push(tx("lab a", X(23), Y(23 * m.rate) - 7, name, "end"));
      } else {
        out.push(tx("lab a", X(16) + 5, Y(16 * m.rate) + 12, name, "start"));
      }
      out.push(tx("num", (L + R) / 2, H - 6, vi ? "(b) góc quay của mặt phẳng dao động" : "(b) the turn of the plane of the swing"));
      return out.join("");
    },
  };
})());
