/* E1, chapter 12, fig:mxw-four. The four equations of Maxwell as the four pictures of figs/E1/e1-12-four.py, each in
   the box x from -1.6 to 1.6 and y from -1.15 to 1.15. (a) Lines of E leave a positive charge through a closed
   surface S. (b) The closed lines of B of a small bar magnet: outside, the lines of two poles at x = +-0.55, traced
   from the north pole as field lines are; inside, an arrow from S to N closes them. (c) A growing B out of the page
   (dots) and a circle of E, clockwise. (d) A current or a growing E out of the page and two circles of B,
   anticlockwise. The reader picks one law: its picture gets a frame and its equation is written under the
   pictures. */
phbFigure("four-equations", (function () {
  var W = 384, H = 336, U = 52, PW = 3.2 * U, PH = 2.3 * U, GAP = 36, ROW = PH + 34;
  var SAYS = ["gauss", "nocharge", "faraday", "ampere"];

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function head(c, x1, y1, x2, y2, h, w) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1)), ux = (x2 - x1) / n, uy = (y2 - y1) / n;
    var bx = x2 - ux * h, by = y2 - uy * h;
    return '<polygon class="' + c + '" points="' + f(x2) + "," + f(y2) + " " + f(bx - uy * w) + "," + f(by + ux * w) +
      " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function circ(c, x, y, r, extra) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"' + (extra || "") + "/>";
  }
  // a run of text with italic, bold and subscript pieces: each piece is a string or [text, "it" | "b" | "sub" | "subit"]
  function mt(parts) {
    var s = "", off = 0;
    parts.forEach(function (p) {
      if (typeof p === "string") p = [p, ""];
      var want = p[1].indexOf("sub") === 0 ? 3 : 0, dy = want - off, cls = p[1] === "sub" ? "sub" : p[1] === "subit" ?
        "sub it" : p[1] === "it" ? "it" : "";
      off = want;
      s += "<tspan" + (cls ? ' class="' + cls + '"' : "") + (p[1] === "b" ? ' font-weight="700"' : "") +
        (dy ? ' dy="' + dy + '"' : "") + ">" + p[0].replace(/ /g, "\u00a0") + "</tspan>";   // spaces at the ends of a piece stay
    });
    return s;
  }
  // the field of the two poles of the magnet, (+1 at x = 0.55, -1 at x = -0.55)
  function pole(x, y) {
    var ex = 0, ey = 0;
    [[1, 0.55], [-1, -0.55]].forEach(function (q) {
      var dx = x - q[1], d3 = Math.pow(dx * dx + y * y, 1.5);
      ex += q[0] * dx / d3; ey += q[0] * y / d3;
    });
    return [ex, ey];
  }
  // the lines of B: from the north pole, ten lines at the angles (k + 1/2) 36 degrees, in steps of 0.01
  var LINES = (function () {
    var out = [], k, n, x, y, e, g, a;
    for (k = 0; k < 10; k++) {
      a = (k + 0.5) * Math.PI / 5; x = 0.55 + 0.05 * Math.cos(a); y = 0.05 * Math.sin(a);
      var pts = [[x, y]];
      for (n = 0; n < 4000; n++) {
        e = pole(x, y); g = Math.sqrt(e[0] * e[0] + e[1] * e[1]);
        var mx = x + 0.005 * e[0] / g, my = y + 0.005 * e[1] / g;   // the midpoint step
        e = pole(mx, my); g = Math.sqrt(e[0] * e[0] + e[1] * e[1]);
        x += 0.01 * e[0] / g; y += 0.01 * e[1] / g;
        pts.push([x, y]);
        if (Math.abs(x) > 5 || Math.abs(y) > 4 || (x + 0.55) * (x + 0.55) + y * y < 0.0025) break;
      }
      out.push(pts);
    }
    return out;
  })();

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { return { law: v.law, say: SAYS[v.law - 1] }; },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi";
      var x0, y0;
      function P(x) { return x0 + U * (x + 1.6); }
      function Q(y) { return y0 + U * (1.15 - y); }
      function inside(p) { return Math.abs(p[0]) <= 1.6 && Math.abs(p[1]) <= 1.15; }
      // a polyline of the points inside the box, cut where it leaves; an arrow head at the middle of the longest piece
      function clipped(c, hc, pts, at) {
        var runs = [], run = [];
        pts.forEach(function (p) {
          if (inside(p)) run.push(p);
          else if (run.length) { runs.push(run); run = []; }
        });
        if (run.length) runs.push(run);
        var s = "";
        runs.forEach(function (r) {
          if (r.length > 1) s += '<polyline class="' + c + '" points="' + r.map(function (p) { return f(P(p[0])) + "," + f(Q(p[1])); }).join(" ") + '"/>';
        });
        if (at < 0) return s;
        var j = Math.min(pts.length - 2, at), a = pts[j], b = pts[j + 1];
        if (inside(b)) s += head(hc, P(a[0]), Q(a[1]), P(b[0]), Q(b[1]), 6, 2.6);
        return s;
      }
      // an arrow head on the circle of radius r about (0, 0) at the angle a (degrees), clockwise or not
      function loopHead(c, r, a, cw) {
        var q = a * Math.PI / 180, px = P(r * Math.cos(q)), py = Q(r * Math.sin(q)), s = cw ? 1 : -1;
        var ux = s * Math.sin(q), uy = s * Math.cos(q);    // page coordinates, y down
        return head(c, px - 4 * ux, py - 4 * uy, px + 3 * ux, py + 3 * uy, 6.5, 2.8);
      }
      function odot(c, x, y, r) { return circ(c, P(x), Q(y), r) + circ(c === "soft" ? "dot-a" : "dot", P(x), Q(y), 1.2); }
      var names = vi ? ["(a) định luật Gauss", "(b) không có từ tích", "(c) định luật Faraday", "(d) định luật Ampère-Maxwell"] :
        ["(a) Gauss’s law", "(b) no magnetic charge", "(c) Faraday’s law", "(d) Ampère-Maxwell law"];
      for (var k = 0; k < 4; k++) {
        x0 = 8 + (k % 2) * (PW + GAP); y0 = 8 + Math.floor(k / 2) * ROW;
        if (k === v.law - 1) {
          out.push('<rect class="soft" x="' + f(x0 - 4) + '" y="' + f(y0 - 4) + '" width="' + f(PW + 8) + '" height="' +
            f(PH + 26) + '" rx="5" opacity="0.9"/>');
        }
        out.push(tx(k === v.law - 1 ? "lab a" : "lab", x0 + PW / 2, y0 + PH + 16, names[k]));
        var a, n, pts;
        if (k === 0) {
          for (n = 0; n < 10; n++) {
            a = (n + 0.5) * Math.PI / 5; pts = [];
            for (var r = 0.2; r < 2.2; r += 0.05) pts.push([r * Math.cos(a), r * Math.sin(a)]);
            out.push(clipped("line", "fill-ink", pts, 16));
          }
          out.push(circ("ref", P(0), Q(0), 0.7 * U));
          out.push(circ("soft", P(0), Q(0), 0.11 * U), tx("lab a", P(0), Q(0) + 4, "+"));
          out.push(tx("lab", P(0.5) + 4, Q(-0.5) + 12, mt([["S", "it"]]), "start"));
        } else if (k === 1) {
          // the head at the top of each arc, where the line is farthest from the axis inside the box
          LINES.forEach(function (l) {
            var at = -1, top = 0;
            l.forEach(function (p, i) { if (inside(p) && Math.abs(p[1]) > top) { top = Math.abs(p[1]); at = i; } });
            out.push(clipped("path", "fill-a", l, top < 1.05 ? at : -1));
          });
          out.push('<rect class="ground" x="' + f(P(-0.7)) + '" y="' + f(Q(0.17)) + '" width="' + f(1.4 * U) +
            '" height="' + f(0.34 * U) + '" rx="1.5"/>');
          out.push(ln("line", P(0), Q(-0.17), P(0), Q(0.17)));
          out.push(ln("soft", P(-0.6), Q(-0.09), P(0.54), Q(-0.09)), head("fill-a", P(0.5), Q(-0.09), P(0.6), Q(-0.09), 6, 2.4));
          out.push(tx("lab", P(0.42), Q(0.06) + 4, "N"), tx("lab", P(-0.42), Q(0.06) + 4, "S"));
          out.push(circ("ref", P(0.6), Q(0), 0.34 * U));
          out.push(tx("lab a", P(1.2), Q(0.85) + 4, mt([["B", "b"]]), "start"));
        } else if (k === 2) {
          for (var i = -2; i <= 2; i++) {
            for (var j = -2; j <= 2; j++) {
              if (0.09 * (i * i + j * j) < 0.5625) out.push(odot("soft", 0.3 * i, 0.3 * j, 0.055 * U));
            }
          }
          out.push(circ("line", P(0), Q(0), 0.95 * U, ' fill-opacity="0"'));
          [90, 210, 330].forEach(function (a2) { out.push(loopHead("fill-ink", 0.95, a2, true)); });
          out.push(tx("lab", P(0.72) + 2, Q(0.72) - 2, mt([["E", "b"]]), "start"));
          out.push(tx("lab a", P(1.0), Q(-0.85) + 4, vi ? mt([["B", "b"], " tăng"]) : mt([["B", "b"], " grows"]), "start"));
        } else {
          out.push(odot("axis", 0, 0, 0.1 * U));
          out.push(tx("num", P(0), Q(-0.1) + 14, vi ? mt([["I", "it"], " hoặc ∂", ["E", "b"], "/∂", ["t", "it"]]) :
            mt([["I", "it"], " or ∂", ["E", "b"], "/∂", ["t", "it"]])));
          [0.6, 0.95].forEach(function (r2) {
            out.push(circ("soft", P(0), Q(0), r2 * U, ' fill-opacity="0"'));
            [90, 210, 330].forEach(function (a2) { out.push(loopHead("fill-a", r2, a2 + (r2 < 0.7 ? 30 : 0), false)); });
          });
          out.push(tx("lab a", P(0.72) + 2, Q(0.72) - 2, mt([["B", "b"]]), "start"));
        }
      }
      // the equation of the law that the reader picked, in integral form
      var eq = [
        ["∮", ["S", "subit"], " ", ["E", "b"], " · d", ["A", "b"], " = ", ["Q", "it"], ["enc", "sub"], "/", ["ε", "it"], ["0", "sub"]],
        ["∮", ["S", "subit"], " ", ["B", "b"], " · d", ["A", "b"], " = 0"],
        ["∮", ["C", "subit"], " ", ["E", "b"], " · d", ["ℓ", "b"], " = −d", ["Φ", "it"], ["B", "subit"], "/d", ["t", "it"]],
        ["∮", ["C", "subit"], " ", ["B", "b"], " · d", ["ℓ", "b"], " = ", ["μ", "it"], ["0", "sub"], ["I", "it"], ["enc", "sub"],
          " + ", ["μ", "it"], ["0", "sub"], ["ε", "it"], ["0", "sub"], " d", ["Φ", "it"], ["E", "subit"], "/d", ["t", "it"]]][v.law - 1];
      out.push(tx("lab a", W / 2, H - 12, mt(eq)));
      return out.join("");
    },
  };
})());
