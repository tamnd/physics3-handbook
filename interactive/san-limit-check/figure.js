/* F1, chapter 12, fig:san-range (sec:san-limits). The range of a projectile on level ground in units of v^2/g, for
   one of three formulas: k = 1 gives sin 2 theta (eq:san-range), k = 2 the formula sin theta of the student and
   k = 3 sin theta cos theta, as in figs/F1/f1-12-range.py. The chosen formula is drawn in the accent and the right
   one, when it is not chosen, as a grey dashed line. Two dots mark the formula at theta and at 90 - theta, and three
   rows at the top say whether the formula passes the checks of the section: zero at 0, zero at 90 degrees and the
   same range at theta and 90 - theta. */
phbFigure("san-limit-check", (function () {
  var W = 400, H = 280, X0 = 56, X1 = 376, Y0 = 248, YK = 150 / 1.1, TOL = 1e-9;
  var NAME = ["<tspan class=\"it\">R</tspan> = <tspan class=\"it\">v</tspan>\u00b2 sin 2\u03b8/<tspan class=\"it\">g</tspan>",
    "<tspan class=\"it\">R</tspan> = <tspan class=\"it\">v</tspan>\u00b2 sin \u03b8/<tspan class=\"it\">g</tspan>",
    "<tspan class=\"it\">R</tspan> = <tspan class=\"it\">v</tspan>\u00b2 sin \u03b8 cos \u03b8/<tspan class=\"it\">g</tspan>"];
  function f(x) { return Number(x).toFixed(2); }
  function X(th) { return X0 + (X1 - X0) * th / 90; }
  function Y(r) { return Y0 - YK * r; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' + s +
      "</text>";
  }
  function range(k, th) {
    var t = th * Math.PI / 180;
    return k === 1 ? Math.sin(2 * t) : k === 2 ? Math.sin(t) : Math.sin(t) * Math.cos(t);
  }
  function curve(c, k) {
    var pts = [];
    for (var th = 0; th <= 90; th += 1) pts.push(f(X(th)) + "," + f(Y(range(k, th))));
    return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>';
  }
  function passes(k) {                          // the three checks: zero at 0, zero at 90, symmetric
    return [Math.abs(range(k, 0)) < TOL, Math.abs(range(k, 90)) < TOL,
      Math.abs(range(k, 20) - range(k, 70)) < TOL && Math.abs(range(k, 35) - range(k, 55)) < TOL];
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = Math.round(v.k);
      return { th: v.th, tm: 90 - v.th, r: range(k, v.th), rm: range(k, 90 - v.th),
        say: k === 1 ? "right" : k === 2 ? "wrong90" : "half" };
    },
    draw: function (v, m, t) {
      var en = t.lang !== "vi", k = Math.round(v.k), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var i, th, ok = passes(k);
      [0.5, 1].forEach(function (r) {
        out.push(ln("grid", X0, Y(r), X1, Y(r)));
        out.push(tx("num", X0 - 6, Y(r) + 4, en ? String(r) : String(r).replace(".", ","), "end"));
      });
      out.push(tx("num", X0 - 6, Y0 + 4, "0", "end"));
      for (th = 0; th <= 90; th += 15) {
        out.push(ln("tick", X(th), Y0, X(th), Y0 + 4));
        out.push(tx("num", X(th), Y0 + 15, String(th)));
      }
      out.push(ln("axis", X0, Y0, X1, Y0));
      out.push(ln("axis", X0, Y0, X0, Y(1.1)));
      out.push(tx("lab", X1, Y0 + 28, en ? "\u03b8 (degrees)" : "\u03b8 (\u0111\u1ed9)", "end"));
      out.push(tx("lab", X0 + 4, Y(1.1) - 4, "<tspan class=\"it\">R</tspan>/(<tspan class=\"it\">v</tspan>\u00b2/<tspan class=\"it\">g</tspan>)", "start"));
      if (k !== 1) {
        out.push(curve("ref", 1));
        out.push(tx("lab", X(45), Y(1) - 6, en ? "right" : "\u0111\u00fang"));
      }
      out.push(curve("path", k));
      // the dots at theta and 90 - theta, and the line between them
      out.push(ln("muted", X(v.th), Y(m.r), X(90 - v.th), Y(m.rm)));
      out.push('<circle class="dot-a" cx="' + f(X(v.th)) + '" cy="' + f(Y(m.r)) + '" r="3.5"/>');
      out.push('<circle class="dot" cx="' + f(X(90 - v.th)) + '" cy="' + f(Y(m.rm)) + '" r="3"/>');
      // the formula and the three checks
      out.push(tx("lab a", X0 + 4, 16, NAME[k - 1], "start"));
      var rows = en ? ["zero at \u03b8 = 0\u00b0", "zero at \u03b8 = 90\u00b0", "same at \u03b8 and 90\u00b0 \u2212 \u03b8"]
        : ["b\u1eb1ng 0 t\u1ea1i \u03b8 = 0\u00b0", "b\u1eb1ng 0 t\u1ea1i \u03b8 = 90\u00b0",
          "nh\u01b0 nhau t\u1ea1i \u03b8 v\u00e0 90\u00b0 \u2212 \u03b8"];
      for (i = 0; i < 3; i++) {
        out.push(tx("lab", X0 + 4, 34 + 15 * i, rows[i] + ":", "start"));
        out.push(tx(ok[i] ? "lab" : "lab a", X0 + 150, 34 + 15 * i,
          ok[i] ? (en ? "passes" : "\u0111\u1ea1t") : (en ? "fails" : "kh\u00f4ng \u0111\u1ea1t"), "start"));
      }
      return out.join("");
    },
  };
})());
