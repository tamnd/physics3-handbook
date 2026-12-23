/* E1, chapter 8, fig:bsv-enclosed. Four long wires seen end on, I1 = 2 A and I2 = 3 A out of the page, I3 = 1 A
   into the page and I4 = 5 A out of the page, and a closed curve C, taken counterclockwise. All as in
   figs/E1/e1-08-enclosed.py: the same wires, the same curve R = 1.35 + 0.18 cos 2phi + 0.08 sin 3phi,
   C = (1.05 R cos phi, 0.8 R sin phi), and the same 4000 steps. The reader moves the curve across by cx and scales it by
   k; cx = 0 and k = 1 are the still picture. The circulation is summed step by step: on a straight step the field of a
   long wire, mu0 I/(2 pi rho) round the wire, gives mu0 I/(2 pi) times the angle that the step makes at the wire. So
   the sum, in units of mu0, is the sum of I times the angle turned round each wire over 2 pi. I_enc counts each wire
   with the number of turns of the curve round it, 1 inside and 0 outside. The grey curve is the curve of the still
   picture; the live curve is in the accent colour, and so are the labels of the wires that it goes round. */
phbFigure("ampere-loop", (function () {
  var WIRES = [[2, -0.75, 0.35], [3, 0.45, 0.55], [-1, 0, -0.45], [5, 2.55, 0.15]], N = 4000;
  var S = 50, XA = 206, YA = 90, W = 440, H = 196;

  function X(x) { return XA + S * x; }
  function Y(y) { return YA - S * y; }
  function curve(cx, k) {
    var c = [], j;
    for (j = 0; j <= N; j++) {
      var ph = 2 * Math.PI * j / N, r = 1.35 + 0.18 * Math.cos(2 * ph) + 0.08 * Math.sin(3 * ph);
      c.push([cx + k * 1.05 * r * Math.cos(ph), k * 0.8 * r * Math.sin(ph)]);
    }
    return c;
  }
  // the angle turned round the point (x, y) along the curve, over 2 pi: 1 inside, 0 outside
  function turns(c, x, y) {
    var j, s = 0;
    for (j = 0; j < N; j++) {
      var a0 = Math.atan2(c[j][1] - y, c[j][0] - x), a1 = Math.atan2(c[j + 1][1] - y, c[j + 1][0] - x), d = a1 - a0;
      if (d > Math.PI) d -= 2 * Math.PI;
      if (d < -Math.PI) d += 2 * Math.PI;
      s += d;
    }
    return s / (2 * Math.PI);
  }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function poly(c, pts, closed) {
    return "<" + (closed ? "polygon" : "polyline") + ' class="' + c + '" points="' +
      pts.map(function (q) { return f(X(q[0])) + "," + f(Y(q[1])); }).join(" ") + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = curve(v.cx, v.k), circ = 0, enc = 0, inside = "";
      WIRES.forEach(function (w) {
        var n = turns(c, w[1], w[2]);
        circ += w[0] * n;
        enc += w[0] * Math.round(n);
        inside += Math.round(n) !== 0 ? "1" : "0";
      });
      // a sum below 1e-9 is round-off of the step sum: show it as zero
      return { cx: v.cx, k: v.k, enc: enc, circ: Math.abs(circ) < 1e-9 ? 0 : circ, inside: inside,
        say: inside.indexOf("1") >= 0 ? "inside" : "none" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi";
      var c = curve(v.cx, v.k), sparse = [], j;
      for (j = 0; j < N; j += 20) sparse.push(c[j]);
      // the curve of the still picture in grey, when the live curve has moved
      if (Math.abs(v.cx) > 1e-9 || Math.abs(v.k - 1) > 1e-9) {
        var c0 = curve(0, 1), s0 = [];
        for (j = 0; j < N; j += 20) s0.push(c0[j]);
        out.push(poly("muted", s0, true));
      }
      out.push(poly("path", sparse, true));
      // two arrows on C, counterclockwise, at the places of the still picture
      [500, 2500].forEach(function (k) {
        var p = [X(c[k][0]), Y(c[k][1])], q = [X(c[k + 5][0]), Y(c[k + 5][1])], b = [X(c[k - 5][0]), Y(c[k - 5][1])];
        var ux = q[0] - b[0], uy = q[1] - b[1], n = Math.sqrt(ux * ux + uy * uy);
        ux /= n; uy /= n;
        var tip = [p[0] + 4 * ux, p[1] + 4 * uy], bx = tip[0] - 8 * ux, by = tip[1] - 8 * uy;
        out.push('<polygon class="fill-a" points="' + f(tip[0]) + "," + f(tip[1]) + " " + f(bx - 3.5 * uy) + "," +
          f(by + 3.5 * ux) + " " + f(bx + 3.5 * uy) + "," + f(by - 3.5 * ux) + '"/>');
      });
      var cl = c[3300];
      out.push(tx("lab a", X(cl[0]) + 9, Y(cl[1]) + 14, it("C"), "start"));
      // the wires: a dot for a current out of the page, a cross for a current into it
      WIRES.forEach(function (w, i) {
        var x = X(w[1]), y = Y(w[2]), r = 5.5, d = 3.4, inn = m.inside.charAt(i) === "1";
        out.push(circ("body", x, y, r));
        if (w[0] > 0) out.push(circ("fill-ink", x, y, 1.3));
        else out.push(ln("line", x - d, y - d, x + d, y + d), ln("line", x - d, y + d, x + d, y - d));
        out.push(tx(inn ? "lab a" : "lab", x, y + 19, it("I") + sub(i + 1) + " = " + Math.abs(w[0]) + " A"));
      });
      // the sum of the currents through the curve
      var terms = [];
      WIRES.forEach(function (w, i) {
        if (m.inside.charAt(i) === "1") terms.push((terms.length ? (w[0] < 0 ? " − " : " + ") : (w[0] < 0 ? "−" : "")) + Math.abs(w[0]));
      });
      var sum = it("I") + sub("enc") + " = " + (terms.length > 1 ? terms.join("") + " = " : "") +
        String(m.enc).replace("-", "−") + " A";
      out.push(tx("num", W / 2, H - 6, sum));
      return out.join("");
    },
  };
})());
