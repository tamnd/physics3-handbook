/* M2, chapter 7, fig:trw-join-pulses. A pulse p(s) = exp(-(s/0.007 s)^2) of height 1 comes from the left on a string
   with the speed v1 = 100 m/s and meets at x = 0 a second string at the same tension. With Z = F_T/v, the second
   string has v2 = v1/(Z2/Z1). Left of the join the string is p(t - x/v1) + R p(t + x/v1), right of it T p(t - x/v2),
   with R = (Z1 - Z2)/(Z1 + Z2) and T = 2 Z1/(Z1 + Z2) (eq:trw-coefficients), as _m2_07.join. The grey dashed string is
   the still picture, Z2/Z1 = 2, at the same time, drawn when the ratio is another. Each pulse that is clear of the
   join has its name over it, or under it when it is upside down; a pulse that has left the picture has none. */
phbFigure("trw-join", (function () {
  var W = 340, H = 176, X0 = 170, XS = 58, Y0 = 102, YS = 36, V1 = 100, WP = 0.007;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function p(s) { return Math.exp(-(s / WP) * (s / WP)); }
  function X(x) { return X0 + XS * x; }
  function Y(y) { return Y0 - YS * y; }
  function coef(r) { return { R: (1 - r) / (1 + r), T: 2 / (1 + r), v2: V1 / r }; }
  function string(c, r, ts) {
    var k = coef(r), left = [], right = [], i, x;
    for (i = 0; i <= 400; i++) {
      x = -2.6 + 2.6 * i / 400;
      left.push(f(X(x)) + "," + f(Y(p(ts - x / V1) + k.R * p(ts + x / V1))));
      x = 2.6 * i / 400;
      right.push(f(X(x)) + "," + f(Y(k.T * p(ts - x / k.v2))));
    }
    return '<polyline class="' + c + '" points="' + left.join(" ") + '"/><polyline class="' + c + '" points="' +
      right.join(" ") + '"/>';
  }
  function zs(n) {
    return '<tspan class="it">μ</tspan><tspan class="sub" dy="3">' + n + '</tspan><tspan dy="-3">, </tspan>' +
      '<tspan class="it">Z</tspan><tspan class="sub" dy="3">' + n + "</tspan>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = coef(v.r), eq = Math.abs(v.r - 1) < 1e-9;
      return { R: eq ? 0 : k.R, T: eq ? 1 : k.T, E: eq ? 1 : 4 * v.r / ((1 + v.r) * (1 + v.r)),
               Rsize: Math.abs(k.R), v2: k.v2, say: eq ? "equal" : v.r > 1 ? "heavier" : "lighter" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var ts = v.t / 1000, vi = t.lang === "vi", k = coef(v.r);
      out.push(ln("grid", X(-2.6), Y(0), X(2.6), Y(0)));
      if (Math.abs(v.r - 2) > 1e-9) {
        out.push(string("alt", 2, ts));
        out.push(ln("alt", 12, 12, 30, 12), tx("num", 34, 15.5, '<tspan class="it">Z</tspan><tspan class="sub" dy="3">2' +
          '</tspan><tspan dy="-3"> = 2</tspan><tspan class="it">Z</tspan><tspan class="sub" dy="3">1</tspan>', "start"));
      }
      out.push(string("path", v.r, ts));
      var y0 = ts < 0 ? p(ts) : m.T * p(ts);
      out.push('<circle class="dot" cx="' + f(X(0)) + '" cy="' + f(Y(y0)) + '" r="2.6"/>');
      // the names of the pulses that are clear of the join and in the picture
      var xi = V1 * ts, xr = -V1 * ts, xt = k.v2 * ts;
      if (xi < -0.6 && xi > -2.3) out.push(tx("lab", X(xi), Y(1) - 6, vi ? "xung tới" : "incident"));
      if (xr < -0.6 && xr > -2.3 && Math.abs(m.R) > 0.04) {
        out.push(tx("lab", X(xr), m.R > 0 ? Y(m.R) - 6 : Y(m.R) + 14, vi ? "phản xạ" : "reflected"));
      }
      if (xt > 0.25 + 0.0035 * k.v2 && xt < 2.3) {
        out.push(tx("lab", Math.min(X(xt), X(2.6) - 30), Y(m.T) - 6, vi ? "truyền qua" : "transmitted"));
      }
      out.push(tx("lab", X(-1.3), H - 6, zs("1")), tx("lab", X(1.3), H - 6, zs("2")));
      // a scale bar of 1 m at the bottom right
      out.push(ln("line", X(1.55), H - 19, X(2.55), H - 19), ln("line", X(1.55), H - 22, X(1.55), H - 16),
        ln("line", X(2.55), H - 22, X(2.55), H - 16), tx("num", X(2.05), H - 6, t.num(1, 0) + " m"));
      return out.join("");
    },
  };
})());
