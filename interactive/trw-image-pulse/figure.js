/* M2, chapter 7, fig:trw-fixed-end. A pulse g(x - t) = h exp(-((x - t)/w)^2) with w = 0.35 moves to the right on a
   string that ends at x = 0, at the speed 1 in the units of the drawing (those of the still picture,
   figs/M2/m2-07-fixed-end.py). Beyond the end the string is imagined to go on, with an image pulse s g(-x - t) that
   moves to the left: s = -1 at a fixed end (a wall), s = +1 at a free end (a ring on a smooth pole). The real string,
   x < 0, is the sum of the two (accent). Beyond the end the pulse and the image go on as dashed grey lines, as in the
   still. The grey strings are the same end at the other times of the still picture, t = -1.4 and 1.4; a grey string
   is left out when the live time is near its own. The heights are in units of h. */
phbFigure("trw-image-pulse", (function () {
  var W = 340, H = 156, X0 = 196, XS = 54, Y0 = 100, YS = 34, WP = 0.35, TREF = [-1.4, 1.4];

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function g(s) { return Math.exp(-(s / WP) * (s / WP)); }
  function X(x) { return X0 + XS * x; }
  function Y(y) { return Y0 - YS * y; }
  function real(t, s) { return function (x) { return g(x - t) + s * g(-x - t); }; }
  function poly(c, fn, a, b) {
    var pts = [];
    for (var k = 0; k <= 300; k++) { var x = a + (b - a) * k / 300; pts.push(f(X(x)) + "," + f(Y(fn(x)))); }
    return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>';
  }
  function sub(s) { return '<tspan class="it">t</tspan><tspan class="sub" dy="3">' + s + "</tspan>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = v.end === 1 ? -1 : 1, fn = real(v.t, s), peak = 0;
      for (var k = 0; k <= 600; k++) {
        var y = fn(-3 + 0.005 * k);
        if (Math.abs(y) > Math.abs(peak) + 1e-12) peak = y;
      }
      var when = v.t < -0.8 ? "before" : v.t > 0.8 ? "after" : "meet";
      return { yend: v.end === 1 ? 0 : 2 * g(v.t), peak: peak, say: (v.end === 1 ? "fixed-" : "free-") + when };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var s = v.end === 1 ? -1 : 1, vi = t.lang === "vi";
      out.push(ln("grid", X(-3), Y(0), X(2.4), Y(0)));
      // the end: a wall, or a smooth pole with a ring
      if (v.end === 1) {
        out.push('<rect class="ground" x="' + f(X(0)) + '" y="' + f(Y(1.5)) + '" width="6" height="' + f(YS * 2.6) + '"/>');
      } else {
        out.push(ln("line", X(0), Y(-1.3), X(0), Y(2.3)));
      }
      // the grey strings of the other times of the still, with their names over or under their pulse
      TREF.forEach(function (tr, i) {
        if (Math.abs(v.t - tr) < 0.06) return;
        out.push(poly("muted", real(tr, s), -3, 0));
      });
      var shown = TREF.map(function (tr) { return Math.abs(v.t - tr) >= 0.06; });
      if (s === -1) {
        if (shown[0]) out.push(tx("num", X(-1.4), Y(1) - 6, sub("1")));
        if (shown[1]) out.push(tx("num", X(-1.4), Y(-1) + 14, sub("3")));
      } else if (shown[0] && shown[1]) {
        out.push(tx("num", X(-1.4), Y(1) - 6, sub("1") + '<tspan dy="-3">, </tspan>' + sub("3")));
      } else if (shown[0] || shown[1]) {
        out.push(tx("num", X(-1.4), Y(1) - 6, sub(shown[0] ? "1" : "3")));
      }
      // beyond the end: the pulse that goes on and the image, dashed, as in the still
      out.push(poly("alt", function (x) { return g(x - v.t); }, 0.02, 2.4));
      out.push(poly("alt", function (x) { return s * g(-x - v.t); }, 0.02, 2.4));
      var xi = -v.t, xp = v.t;
      if (xi >= 0.5 && xi <= 2.0) {
        out.push(tx("num", X(xi), s < 0 ? Y(-1) + 14 : Y(1) - 6, vi ? "ảnh" : "image"));
      }
      if (xp >= 0.5 && xp <= 2.0) out.push(tx("num", X(xp), Y(1) - 6, vi ? "xung" : "pulse"));
      // the real string and its end
      out.push(poly("path", real(v.t, s), -3, 0));
      if (v.end === 2) out.push('<circle class="body" cx="' + f(X(0)) + '" cy="' + f(Y(m.yend)) + '" r="3.6"/>');
      else out.push('<circle class="dot-a" cx="' + f(X(0)) + '" cy="' + f(Y(0)) + '" r="2.6"/>');
      // the name of the end, at the top beside it
      out.push(tx("lab", X(0) + 10, 14, vi ? (v.end === 1 ? "tường" : "vòng trên cột") :
        (v.end === 1 ? "wall" : "ring on a pole"), "start"));
      return out.join("");
    },
  };
})());
