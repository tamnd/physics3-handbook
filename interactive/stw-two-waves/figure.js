/* M2, chapter 8, fig:stw-two-waves. Two harmonic waves on a string, y1 = A cos(w t - k x) moving right and
   y2 = r A cos(w t + k x) moving left, and their sum y = y1 + y2. For r = 1 the sum is 2A cos(k x) cos(w t)
   (eq:stw-standing): it stands still at the nodes x = lambda/4, 3 lambda/4, ... As in the still picture,
   figs/M2/m2-08-two-waves.py, x runs over two wavelengths, y1 is in the accent, y2 grey dashed and the sum in ink;
   the reader sets the time t/T and the size r of the left wave. The dashed grey envelope is the largest swing of
   the sum at each x, sqrt(1 + r^2 + 2 r cos(2 k x)) A; the open circles are the nodes (r = 1) or the places of the
   smallest swing (r < 1). At the start values, t = 0 and r = 1, the picture is the first row of the still. The
   names y1, y2 and y sit in the right margin at the height where each curve ends, at least 12 px apart. */
phbFigure("stw-two-waves", (function () {
  var W = 340, H = 196, X0 = 22, XS = 135, YC = 104, YS = 36;   // 2 wavelengths over 270 px, A = 36 px

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function X(x) { return X0 + XS * x; }
  function Y(y) { return YC - YS * y; }
  function curve(c, fn) {
    var pts = [];
    for (var i = 0; i <= 270; i++) { var x = 2 * i / 270; pts.push(f(X(x)) + "," + f(Y(fn(x)))); }
    return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>';
  }
  function arrow(c, x1, x2, y) {
    var d = x2 > x1 ? -5 : 5;
    return ln(c, x1, y, x2, y) + '<path class="' + c + ' head" d="M' + f(x2) + "," + f(y) + " L" + f(x2 + d) + "," +
      f(y - 3) + " L" + f(x2 + d) + "," + f(y + 3) + ' Z"/>';
  }
  function sym(s, sub) {
    return '<tspan class="it">' + s + "</tspan>" + (sub ? '<tspan class="sub" dy="3">' + sub + "</tspan>" : "");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var wt = 2 * Math.PI * v.t, r = v.r;
      var say = r === 1 ? "equal" : r === 0 ? "one" : "unequal";
      return { y0: Math.cos(wt) * (1 + r), amax: 1 + r, amin: 1 - r, say: say };
    },
    draw: function (v, m, t) {
      var K = 2 * Math.PI, wt = 2 * Math.PI * v.t, r = v.r, k;
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      for (k = 1; k <= 4; k++) out.push(ln("grid", X(k / 2), Y(2.1), X(k / 2), Y(-2.1)));
      out.push(ln("axis", X(0), YC, X(2), YC));
      for (k = 0; k <= 4; k++) {
        var lab = ["0", "λ/2", "λ", "3λ/2", "2λ"][k];
        out.push(tx("num", X(k / 2), Y(-2.1) + 12, lab));
      }
      out.push(tx("lab", X(2) + 16, Y(-2.1) + 12, sym("x"), "start"));
      // the envelope of the sum
      function env(x) { return Math.sqrt(1 + r * r + 2 * r * Math.cos(2 * K * x)); }
      out.push(curve("ref", env), curve("ref", function (x) { return -env(x); }));
      out.push(curve("alt", function (x) { return r * Math.cos(wt + K * x); }));
      out.push(curve("path", function (x) { return Math.cos(wt - K * x); }));
      out.push(curve("line", function (x) { return Math.cos(wt - K * x) + r * Math.cos(wt + K * x); }));
      [0.25, 0.75, 1.25, 1.75].forEach(function (xn) {
        var yn = Math.cos(wt - K * xn) + r * Math.cos(wt + K * xn);
        out.push('<circle class="body" cx="' + f(X(xn)) + '" cy="' + f(Y(yn)) + '" r="2.6"/>');
      });
      // the directions of the two waves, over the plot
      out.push(arrow("force", X(0.04), X(0.3), 13), tx("lab a", X(0.32) + 4, 17, sym("y", "1"), "start"));
      if (r > 0) out.push(arrow("vel", X(1.96), X(1.7), 13), tx("lab", X(1.68) - 4, 17, sym("y", "2"), "end"));
      // the names at the right ends, pushed at least 12 px apart
      var names = [{ y: Y(Math.cos(wt)), s: sym("y", "1"), c: "lab a" }, { y: Y(m.y0), s: sym("y"), c: "lab" }];
      if (r > 0) names.push({ y: Y(r * Math.cos(wt)), s: sym("y", "2"), c: "lab" });
      names.sort(function (a, b) { return a.y - b.y; });
      for (k = 1; k < names.length; k++) if (names[k].y - names[k - 1].y < 14) names[k].y = names[k - 1].y + 14;
      var over = names[names.length - 1].y - (H - 26);
      if (over > 0) names.forEach(function (n) { n.y -= over; });
      names.forEach(function (n) { out.push(tx(n.c, X(2) + 8, n.y + 4, n.s, "start")); });
      out.push(tx("lab", X(1), 17, sym("t") + " = " + t.num(v.t, 3) + " " + sym("T")));
      return out.join("");
    },
  };
})());
