/* B1, chapter 9, fig:mus-pipes. One mode of a pipe of length L, open at both ends or closed at the left end, with
   v = 343 m/s and no end correction. The open pipe has n = j half wavelengths in it and f_n = n v/(2L)
   (eq:mus-open-pipe); the closed pipe has n = 2j - 1 quarter wavelengths and f_n = n v/(4L) (eq:mus-closed-pipe),
   where j counts the modes from the lowest. Ink: the envelope of the motion of the air, largest at an open end and
   zero at a closed end. Accent: the envelope of the change of pressure, zero at an open end and largest at a closed
   end. The pipe is drawn to scale, 400 px to the metre. The still picture shows the first three modes of each pipe. */
phbFigure("mus-pipes", (function () {
  var V = 343, W = 480, H = 250, X0 = 40, PXM = 400, YP = 118, HW = 42;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function pair(c, x1, g) {   // a curve and its mirror about the axis of the pipe, g(s) from 0 to 1 along it
    var up = [], low = [], k, s;
    for (k = 0; k <= 160; k++) {
      s = k / 160;
      up.push(f(X0 + (x1 - X0) * s) + "," + f(YP - 0.78 * HW * g(s)));
      low.push(f(X0 + (x1 - X0) * s) + "," + f(YP + 0.78 * HW * g(s)));
    }
    return '<polyline class="' + c + '" points="' + up.join(" ") + '"/><polyline class="' + c + '" points="' +
      low.join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var closed = v.closed >= 0.5, n = closed ? 2 * v.j - 1 : v.j;
      return {
        n: n,
        j: v.j,
        f: closed ? n * V / (4 * v.L) : n * V / (2 * v.L),
        lam: closed ? 4 * v.L / n : 2 * v.L / n,
        say: closed ? "closed" : "open",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", closed = v.closed >= 0.5, n = m.n, x1 = X0 + PXM * v.L, yd = YP + HW + 26;
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push(ln("line", 24, 22, 50, 22), tx("lab", 56, 26, vi ? "chuyển động của không khí" : "motion of the air", "start"));
      out.push(ln("path", 250, 22, 276, 22), tx("lab", 282, 26, vi ? "thay đổi của áp suất" : "change of pressure", "start"));
      if (closed) {
        out.push(pair("line", x1, function (s) { return Math.abs(Math.sin(n * Math.PI * s / 2)); }));
        out.push(pair("path", x1, function (s) { return Math.abs(Math.cos(n * Math.PI * s / 2)); }));
      } else {
        out.push(pair("line", x1, function (s) { return Math.abs(Math.cos(n * Math.PI * s)); }));
        out.push(pair("path", x1, function (s) { return Math.abs(Math.sin(n * Math.PI * s)); }));
      }
      out.push(ln("muted", X0, YP - HW, x1, YP - HW), ln("muted", X0, YP + HW, x1, YP + HW));
      if (closed) out.push('<rect class="fill-ink" x="' + f(X0 - 5) + '" y="' + f(YP - HW - 2) + '" width="5" height="' +
        f(2 * HW + 4) + '"/>');
      out.push(tx("lab", x1 + 8, YP + 4, it("n") + " = " + n, "start"));
      out.push(ln("ref", X0, yd, x1, yd), ln("ref", X0, yd - 5, X0, yd + 5), ln("ref", x1, yd - 5, x1, yd + 5));
      out.push(tx("num", (X0 + x1) / 2, yd + 16, it("L") + " = " + t.num(v.L, 3) + " m"));
      out.push(tx("num", X0, H - 14, (closed ? (vi ? "kín ở đầu bên trái" : "closed at the left end") :
        (vi ? "hở cả hai đầu" : "open at both ends")), "start"));
      return out.join("");
    },
  };
})());
