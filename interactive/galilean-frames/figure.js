/* M1, chapter 2, fig:galilean-frames. A passenger in a train that moves at v0 drops a ball from rest at the height
   h = 1.25 m; the dots give the ball every 0.1 s. Left, the frame of the train: the ball falls straight down. Right,
   the frame of the ground: the ball moves on x = v0 t, y = h - g t^2/2, and the coach, grey at the start and black
   at the landing, moves with it. The ball lands under the hand in both frames after sqrt(2h/g) = 0.50 s. The
   drawing is that of the still picture, figs/M1/m1-02-galilean-frames.py: a coach 2.6 m long and 2.2 m high, a
   person of height h/0.73 whose hand is at h, a ball of radius 0.05 m. At v0 = 3.0 m/s it is the still picture. */
phbFigure("galilean-frames", (function () {
  var G = 9.81, HB = 1.25, DT = 0.1, R = 0.05, PH = HB / 0.73;
  var W = 360, H = 148, S = 36, FY = 110;
  var LX = 18 + 0.45 * S, RX = 18 + 2.9 * S + 22 + 0.5 * S;   // where x = 0 is in each panel

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function arrow(c, x1, y1, x2, y2) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1)), ux = (x2 - x1) / n, uy = (y2 - y1) / n;
    var h = 6, w = 3.2, bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  // the coach from x0 to x0 + 2.6 m, and a person with the feet at xp whose hand, held forward, is at the height h
  function coach(c, ox, x0) {
    return '<rect class="' + c + '" x="' + f(ox + S * x0) + '" y="' + f(FY - S * 2.2) + '" width="' + f(S * 2.6) +
      '" height="' + f(S * 2.2) + '"/>';
  }
  function person(c, ox, xp) {
    var X = function (x) { return ox + S * x; }, Y = function (y) { return FY - S * y; };
    var hr = 0.11 * PH, hip = 0.48 * PH, neck = 0.78 * PH, sh = 0.73 * PH, out = [];
    out.push(ln(c, X(xp), Y(hip), X(xp), Y(neck)));
    out.push(ln(c, X(xp), Y(hip), X(xp - 0.13 * PH), Y(0)), ln(c, X(xp), Y(hip), X(xp + 0.13 * PH), Y(0)));
    out.push(ln(c, X(xp), Y(sh), X(xp + 0.32 * PH), Y(sh)));
    out.push(ln(c, X(xp), Y(sh), X(xp - 0.12 * PH), Y(sh - 0.26 * PH)));
    out.push('<circle class="' + (c === "line" ? "body" : c) + '" cx="' + f(X(xp)) + '" cy="' +
      f(Y(neck + hr + 0.02 * PH)) + '" r="' + f(S * hr) + '"/>');
    return out.join("");
  }
  function times(tf) {
    var ts = [];
    for (var k = 0; k * DT <= tf; k++) ts.push(k * DT);
    ts.push(tf);
    return ts;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var T = Math.sqrt(2 * HB / G);
      return { v0: v.v0, T: T, d: v.v0 * T, say: v.v0 === 0 ? "rest" : "moving" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var xh = 0.2 + 0.32 * PH + R, ts = times(m.T), k, y, pts;
      function by(tt) { var yy = HB - 0.5 * G * tt * tt; return yy < R ? yy + R : yy; }
      // the frame of the train
      out.push(coach("line", LX, -0.3), person("line", LX, 0.2));
      out.push(ln("path", LX + S * xh, FY - S * HB, LX + S * xh, FY));
      for (k = 0; k < ts.length; k++) {
        out.push('<circle class="soft" cx="' + f(LX + S * xh) + '" cy="' + f(FY - S * by(ts[k])) + '" r="2.4"/>');
      }
      out.push(arrow("vel", LX + S * 1.9, FY - S * 1.5, LX + S * 1.9, FY - S * 0.9));
      out.push(tx("lab vel", LX + S * 1.9 + 5, FY - S * 1.15, "g", "start"));
      out.push(tx("lab", LX + S * 1.0, H - 10, t.lang === "vi" ? "hệ quy chiếu của tàu, S′" : "frame of the train, S′"));
      // the frame of the ground
      out.push('<rect class="ground" x="' + f(RX - S * 0.5) + '" y="' + FY + '" width="' + f(S * 5.6) + '" height="4"/>');
      if (v.v0 > 0) out.push(coach("muted", RX, -0.3), person("muted", RX, 0.2));
      out.push(coach("line", RX, -0.3 + m.d), person("line", RX, 0.2 + m.d));
      pts = [];
      for (k = 0; k <= 40; k++) {
        var tt = m.T * k / 40;
        pts.push(f(RX + S * (xh + v.v0 * tt)) + "," + f(FY - S * (HB - 0.5 * G * tt * tt)));
      }
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      for (k = 0; k < ts.length; k++) {
        out.push('<circle class="soft" cx="' + f(RX + S * (xh + v.v0 * ts[k])) + '" cy="' + f(FY - S * by(ts[k])) +
          '" r="2.4"/>');
      }
      if (v.v0 > 0) {
        out.push(arrow("vel", RX + S * 0.6, FY - S * 2.5, RX + S * (0.6 + 0.3 * v.v0), FY - S * 2.5));
      }
      // above the roofs, 2.2 m, where no wall of a coach can cross it
      out.push(tx("lab", RX + S * (0.7 + 0.3 * v.v0), FY - S * 2.5 + 4,
        '<tspan class="it" font-weight="700">v</tspan><tspan class="sub" dy="3">0</tspan><tspan dy="-3" dx="3">= ' +
        t.num(v.v0, 1) + " m/s</tspan>", "start"));
      out.push(tx("lab", RX + S * 2.0, H - 10, t.lang === "vi" ? "hệ quy chiếu của mặt đất, S" : "frame of the ground, S"));
      return out.join("");
    },
  };
})());
