/* S14, chapter 5, fig:tdm-head-to-tail (sec:tdm-vectors). Adding two vectors head to tail on squared paper, as in
   the still figs/S14/s14-05-head-to-tail.py. The reader sets the parts of A and B in squares, -3 to 3 each; the start
   is A = (3, 1) and B = (1, 2), so the sum is (4, 3), 5 squares long. (a) A from the tail point, B from the head of A,
   and the accent sum from the tail of A to the head of B. (b) Both orders from one point: a parallelogram with the
   accent sum as its diagonal. Both panels show the same part of the squared paper: the squares that hold the tail
   point, A, B and A + B, with one square to spare on each side, at up to 38 px per square, as large as the panel allows, centred in it. When A and B lie on one line, the sum
   is drawn a little to one side of them, so that the arrows can be seen. */
phbFigure("tdm-add-vectors", (function () {
  var W = 600, H = 292, PX = [15, 310], PW = 275, PY = 8, PH = 236;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "start") + '"' +
      (extra || "") + ">" + s + "</text>";
  }
  function poly(c, p) {
    return '<polygon class="' + c + '" points="' + p.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" ") +
      '"/>';
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  var BOLD = ' style="font-weight:700"';
  // an arrow from p to q in px; the sum has the accent line and head
  function arrow(p, q, acc) {
    var dx = q[0] - p[0], dy = q[1] - p[1], n = Math.sqrt(dx * dx + dy * dy), hd = 8;
    if (n < 0.5) return "";
    var ux = dx / n, uy = dy / n, h = Math.min(hd, n), bx = q[0] - ux * h, by = q[1] - uy * h, w = hd * 0.38;
    return ln(acc ? "path" : "line", p[0], p[1], bx, by) +
      poly(acc ? "fill-a" : "fill-ink", [q, [bx - uy * w, by + ux * w], [bx + uy * w, by - ux * w]]);
  }
  // a label beside the middle of the arrow p to q, on the side away from the point c
  function label(p, q, c, s, acc) {
    var mx = (p[0] + q[0]) / 2, my = (p[1] + q[1]) / 2, dx = q[0] - p[0], dy = q[1] - p[1];
    var n = Math.sqrt(dx * dx + dy * dy);
    if (n < 0.5) return "";
    var nx = -dy / n, ny = dx / n;
    if ((mx - c[0]) * nx + (my - c[1]) * ny < 0) { nx = -nx; ny = -ny; }
    var x = mx + nx * 11, y = my + ny * 11 + 4;
    var anchor = nx > 0.35 ? "start" : nx < -0.35 ? "end" : "middle";
    return tx(acc ? "lab a" : "lab", x, y, s, anchor, BOLD);
  }
  function len(x, y) { return Math.sqrt(x * x + y * y); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var sx = v.Ax + v.Bx, sy = v.Ay + v.By, a = len(v.Ax, v.Ay), b = len(v.Bx, v.By), s = len(sx, sy);
      var cr = v.Ax * v.By - v.Ay * v.Bx, dt = v.Ax * v.Bx + v.Ay * v.By, say;
      if (a < 1e-9 || b < 1e-9) say = "one";
      else if (s < 1e-9) say = "zero";
      else if (Math.abs(cr) < 1e-9) say = dt > 0 ? "parallel" : "opposite";
      else if (Math.abs(dt) < 1e-9) say = "right-angle";
      else say = "base";
      return { sx: sx, sy: sy, a: a, b: b, s: s, ab: a + b, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, k;
      var A = [v.Ax, v.Ay], B = [v.Bx, v.By], Sm = [m.sx, m.sy], O = [0, 0], P = [O, A, B, Sm];
      var x0 = Math.min.apply(null, P.map(function (q) { return q[0]; })) - 1;
      var x1 = Math.max.apply(null, P.map(function (q) { return q[0]; })) + 1;
      var y0 = Math.min.apply(null, P.map(function (q) { return q[1]; })) - 1;
      var y1 = Math.max.apply(null, P.map(function (q) { return q[1]; })) + 1;
      var sum = "A + B", lab2 = "A + B = B + A";
      var S = Math.min(38, PW / (x1 - x0), PH / (y1 - y0)), line = Math.abs(v.Ax * v.By - v.Ay * v.Bx) < 1e-9;
      for (i = 0; i < 2; i++) {
        var ox = PX[i] + (PW - (x1 - x0) * S) / 2, oy = PY + (PH - (y1 - y0) * S) / 2;
        var pt = function (q) { return [ox + (q[0] - x0) * S, oy + (y1 - q[1]) * S]; };
        for (k = x0; k <= x1; k++) out.push(ln("grid", pt([k, 0])[0], oy, pt([k, 0])[0], oy + (y1 - y0) * S));
        for (k = y0; k <= y1; k++) out.push(ln("grid", ox, pt([0, k])[1], ox + (x1 - x0) * S, pt([0, k])[1]));
        var o = pt(O), a = pt(A), b = pt(B), s = pt(Sm), so = o, ss = s;
        if (line && m.s > 1e-9) {
          // on one line: move the sum 8 px to its left, seen along it
          var dl = Math.sqrt(Math.pow(s[0] - o[0], 2) + Math.pow(s[1] - o[1], 2)), qx = (s[1] - o[1]) / dl * 8, qy = -(s[0] - o[0]) / dl * 8;
          so = [o[0] + qx, o[1] + qy]; ss = [s[0] + qx, s[1] + qy];
        }
        if (i === 0) {
          var c = [(o[0] + a[0] + s[0]) / 3, (o[1] + a[1] + s[1]) / 3];
          var back = line && m.s > 1e-9 && v.Ax * v.Bx + v.Ay * v.By < 0;
          if (back) {
            // A and B point opposite ways: B goes 8 px to the other side, and the name of A sits past its head
            var dx = so[0] - o[0], dy = so[1] - o[1];
            var a2 = [a[0] - dx, a[1] - dy], s2 = [s[0] - dx, s[1] - dy], ua = [a[0] - o[0], a[1] - o[1]];
            var na = Math.sqrt(ua[0] * ua[0] + ua[1] * ua[1]);
            out.push(arrow(so, ss, 1), arrow(o, a, 0), arrow(a2, s2, 0));
            out.push(label(a2, s2, o, "B"));
            out.push(tx("lab", a[0] + ua[0] / na * 12, a[1] + ua[1] / na * 12 + 4, "A", "middle", BOLD));
          } else {
            out.push(arrow(so, ss, 1), arrow(o, a, 0), arrow(a, s, 0));
            out.push(label(o, a, line ? so : c, "A"), label(a, s, line ? so : c, "B"));
          }
          // the sum is labelled on the other side from the head of A
          out.push(label(so, ss, line ? o : a, sum, 1));
        } else {
          var cc = [(o[0] + s[0]) / 2, (o[1] + s[1]) / 2];
          out.push(arrow(so, ss, 1), arrow(o, a, 0), arrow(a, s, 0), arrow(o, b, 0), arrow(b, s, 0));
          out.push(label(o, a, cc, "A"), label(b, s, cc, "A"), label(o, b, cc, "B"), label(a, s, cc, "B"));
          if (m.s > 1e-9) out.push(tx("lab a", PX[1] + PW / 2, oy + (y1 - y0) * S + 16, lab2, "middle", BOLD));
        }
        out.push(circ("dot", o[0], o[1], 2.2));
        out.push(tx("lab", PX[i] + PW / 2, H - 8, i ? "(b)" : "(a)", "middle"));
      }
      return out.join("");
    }
  };
})());
