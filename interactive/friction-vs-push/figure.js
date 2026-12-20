/* M1, chapter 4, fig:friction-vs-push. A box of weight 20 N on a level floor, mu_s = 0.50 and mu_k = 0.35, the
   numbers of figs/M1/m1-04-friction-vs-push.py. While the push F is at most mu_s F_N = 10 N the box stays at rest and
   the static friction is F_f = F. For a larger push the box slides, F_f = mu_k F_N = 7 N, and the net force F - F_f
   gives a = (F - F_f) g / 20 N with g = 9.81 m/s^2. Left, the box with its four forces at 3.5 px for each newton, and
   its acceleration. Right, F_f against F: the grey curve of the still picture and, in red, the part up to the push. */
phbFigure("friction-vs-push", (function () {
  var G = 9.81, WT = 20, FS = 0.5 * 20, FK = 0.35 * 20, K = 3.5;
  var W = 360, H = 200, BX = 70, BW = 50, BT = 98, FL = 130;       // the box: left side, width, top; the floor
  var X0 = 200, X1 = 340, Y0 = 165, FMAX = 16, KY = 11;
  function X(F) { return X0 + (X1 - X0) * F / FMAX; }
  function Y(f) { return Y0 - KY * f; }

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
    var h = Math.min(6, n), w = 3.2, bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function poly(c, ps) {
    return '<polyline class="' + c + '" points="' + ps.map(function (p) { return f(X(p[0])) + "," + f(Y(p[1])); })
      .join(" ") + '"/>';
  }
  function vec(s) {   // a bold upright F with an italic subscript
    return '<tspan font-weight="700">F</tspan>' + (s ? '<tspan class="sub it" dy="3">' + s + "</tspan>" : "");
  }
  function sym(s, i) { return '<tspan class="it">' + s + '</tspan><tspan class="sub it" dy="3">' + i + "</tspan>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var F = v.F, slides = F > FS, ff = slides ? FK : F, net = F - ff;
      return { F: F, f: ff, net: net, a: net * G / WT, say: slides ? "slides" : F === FS ? "peak" : "rest" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, vi = t.lang === "vi";
      var slides = m.say === "slides", cy = (BT + FL) / 2;
      // the floor, the box and its four forces
      out.push('<rect class="ground" x="8" y="' + FL + '" width="158" height="7"/>');
      out.push('<rect class="soft" x="' + BX + '" y="' + BT + '" width="' + BW + '" height="' + (FL - BT) + '"/>');
      if (m.F > 0) out.push(arrow("vel", BX - K * m.F, cy, BX, cy));
      if (m.F > 0) {   // the name over the arrow, or left of it when the arrow is short
        out.push(K * m.F >= 14 ? tx("lab", BX - K * m.F / 2, cy - 6, vec("")) : tx("lab", BX - K * m.F - 3, cy + 4, vec(""), "end"));
      }
      if (m.f > 0) {
        out.push(arrow("force", BX + BW / 2, FL - 6, BX + BW / 2 - K * m.f, FL - 6));
        // its name under the floor, below the head of the arrow and left of the weight
        out.push(tx("lab a", Math.min(BX + BW / 2 - K * m.f + 6, BX + 24), FL + 19, vec("f"), "end"));
      }
      out.push(arrow("vel", BX + 30, cy, BX + 30, cy + K * WT), tx("lab", BX + 34, cy + K * WT - 2, vec("g"), "start"));
      out.push(arrow("vel", BX + 20, cy, BX + 20, cy - K * WT), tx("lab", BX + 16, cy - K * WT + 6, vec("N"), "end"));
      if (slides) {   // the acceleration, 8 px for each m/s^2, right of the box
        var al = 8 * m.a;
        out.push(arrow("force", BX + BW + 6, BT + 5, BX + BW + 6 + al, BT + 5));
        out.push(tx("lab vel a", BX + BW + 10 + al, BT + 9, "a", "start"));
      }
      // the plot of F_f against F
      for (k = 4; k <= 12; k += 4) {
        out.push(ln("grid", X0, Y(k), X1, Y(k)), tx("num", X0 - 4, Y(k) + 3.5, String(k), "end"));
      }
      for (k = 0; k <= FMAX; k += 4) out.push(tx("num", X(k), Y0 + 13, String(k)));
      out.push(ln("axis", X0, Y0, X1, Y0), ln("axis", X0, Y0, X0, Y(12.6)));
      out.push(tx("lab", X0 - 20, 14, sym("F", "f") + '<tspan dy="-3" dx="3">(N)</tspan>', "start"));
      out.push(tx("lab", X1, Y0 + 27, '<tspan class="it">F</tspan> (N)', "end"));
      out.push(ln("ref", X0, Y(FS), X(FS), Y(FS)));
      out.push(tx("lab", X0 - 4, Y(FS) + 3.5, sym("μ", "s") + '<tspan dy="-3" class="it">F</tspan><tspan class="sub it" dy="3">N</tspan>', "end"));
      out.push(tx("lab", X1, Y(FK) - 10, sym("μ", "k") + '<tspan dy="-3" class="it">F</tspan><tspan class="sub it" dy="3">N</tspan>', "end"));
      out.push(poly("muted", [[0, 0], [FS, FS]]), poly("muted", [[FS, FK], [FMAX, FK]]), poly("ref", [[FS, FS], [FS, FK]]));
      out.push(tx(slides ? "num" : "num a", X(4.5), Y(8.5), vi ? "đứng yên" : "at rest"));
      out.push(tx(slides ? "num a" : "num", X(13), Y(4.5), vi ? "trượt" : "slides"));
      out.push(poly("path", slides ? [[0, 0], [FS, FS], [FS, FK], [m.F, FK]] : [[0, 0], [m.F, m.F]]));
      out.push('<circle class="dot-a" cx="' + f(X(m.F)) + '" cy="' + f(Y(m.f)) + '" r="3.6"/>');
      return out.join("");
    },
  };
})());
