/* Q1, chapter 13, fig:sch-shooting. The shooting method of eq:sch-shoot for an electron in the well of
   fig:sch-finite-well, 1 nm wide with walls of 5 eV, for the energy E in eV from 0.05 to 4.95. As in the program of
   the text, psi starts at 0 and 1e-6 at x = -1 nm and is stepped with h = 0.001 nm and the factor 26.25 per eV nm^2;
   here it is stepped to x = 1.5 nm, half a nanometre into the right wall, so that near a level the tail is still
   small. The model gives end = psi(1.5 nm) in units of the largest |psi| inside the well, the number of nodes inside
   the well (changes of sign for 0 < x < 1), and the sentence: near if |end| < 0.5, else up or down by the sign of
   the end. The figure draws psi/max from x = -0.5 nm, cut where it leaves the frame at 1.6. */
phbFigure("sch-shooting", (function () {
  var W = 440, H = 240, X0 = 40, X1 = 300, YT = 25, YB = 205, TOP = 1.6;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  function sup(s) { return '<tspan class="sup" dy="-5">' + s + '</tspan><tspan dy="5">\u200b</tspan>'; }
  function poly(c, pts) { return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>'; }
  function rect(c, x, y, w, h) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"/>';
  }
  function dot(c, x, y) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="3.5"/>'; }
  function neg(s) { return s.replace("-", "\u2212"); }
  function PX(x) { return X0 + (x + 0.5) / 2 * (X1 - X0); }
  function PY(y) { return (YT + YB) / 2 - y / TOP * (YB - YT) / 2; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var h = 0.001, p0 = 0, p1 = 1e-6, big = 0, nodes = 0, xs = [], ps = [], j, x, U, p2, end;
      for (j = 1; j < 2500; j += 1) {
        x = -1.0 + j * h;
        U = (x > 0 && x < 1) ? 0.0 : 5.0;
        p2 = 2 * p1 - p0 + 26.25 * (U - v.E) * p1 * h * h;
        p0 = p1;
        p1 = p2;
        x = x + h;
        if (x > 0 && x < 1) {
          if (Math.abs(p1) > big) big = Math.abs(p1);
          if (p1 * p0 < 0) nodes += 1;
        }
        if (j % 5 === 4 && x >= -0.5) { xs.push(x); ps.push(p1); }
      }
      end = p1 / big;
      return { end: end, nodes: nodes, xs: xs, ps: ps, big: big,
        say: Math.abs(end) < 0.5 ? "near" : (end > 0 ? "up" : "down") };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], x0 = 312, pts = [], i, y;
      out.push(rect("fill-grid", PX(-0.5), YT, PX(0) - PX(-0.5), YB - YT));
      out.push(rect("fill-grid", PX(1), YT, PX(1.5) - PX(1), YB - YT));
      out.push(ln("axis", X0, YB, X1 + 8, YB), ln("axis", X0, YB, X0, YT - 8));
      [-0.5, 0, 0.5, 1, 1.5].forEach(function (x) {
        var s = (x === 0 || x === 1) ? t.num(x, 0) : t.num(x, 1);
        out.push(ln("tick", PX(x), YB, PX(x), YB + 4), tx("num", PX(x), YB + 16, neg(s)));
      });
      out.push(tx("num", X1 - 22, YB + 30, it("x") + " (nm)", "start"));
      out.push(tx("num", X0 + 6, YT - 8, it("ψ"), "start"));
      out.push(ln("muted", X0, PY(0), X1, PY(0)));
      for (i = 0; i < m.xs.length; i += 1) {
        y = m.ps[i] / m.big;
        if (Math.abs(y) > TOP) {
          pts.push(f(PX(m.xs[i])) + "," + f(PY(y > 0 ? TOP : -TOP)));
          break;
        }
        pts.push(f(PX(m.xs[i])) + "," + f(PY(y)));
      }
      out.push(poly("path", pts));
      out.push(tx("lab", x0, 50, it("U") + sub("0") + " = 5 eV", "start"));
      out.push(tx("lab a", x0, 75, it("E") + " = " + t.num(v.E, 3) + " eV", "start"));
      return out.join("");
    },
  };
})());
