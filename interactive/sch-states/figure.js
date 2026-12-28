/* Q1, chapter 13, fig:sch-box-sloshing. The sum of the two lowest states of a box, eq:sch-two-states, at the time t in
   units of the period T = h/(E_2 - E_1), from 0 to 1. The density in units of 1/L is eq:sch-two-density,
   sin^2(pi u) + sin^2(2 pi u) + 2 sin(pi u) sin(2 pi u) cos(2 pi t/T) with u = x/L, and the mean position is
   eq:sch-two-mean, mean = <x>/L = 1/2 - (16/(9 pi^2)) cos(2 pi t/T). The grey curve is the density averaged over a
   period, sin^2(pi u) + sin^2(2 pi u). The dot on the axis marks the mean position. */
phbFigure("sch-states", (function () {
  var W = 440, H = 240, X0 = 40, X1 = 290, Y0 = 195, YT = 30, TOP = 3.2;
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
  function PX(u) { return X0 + u * (X1 - X0); }
  function PY(d) { return Y0 - d / TOP * (Y0 - YT); }
  function dens(u, c) {
    var s1 = Math.sin(Math.PI * u), s2 = Math.sin(2 * Math.PI * u);
    return s1 * s1 + s2 * s2 + 2 * s1 * s2 * c;
  }
  function curve(cls, c, w) {
    var pts = [], i, u;
    for (i = 0; i <= 200; i += 1) {
      u = i / 200;
      pts.push(f(PX(u)) + "," + f(PY(w * dens(u, c))));
    }
    return poly(cls, pts);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var mean = 0.5 - 16 / (9 * Math.PI * Math.PI) * Math.cos(2 * Math.PI * v.t);
      return { mean: mean, say: mean < 0.45 ? "left" : (mean > 0.55 ? "right" : "middle") };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], x0 = 305;
      out.push(ln("axis", X0, Y0, X1 + 8, Y0), ln("axis", X0, Y0, X0, YT - 8), ln("line", X1, Y0, X1, YT - 8));
      [0, 0.5, 1].forEach(function (u) {
        out.push(ln("tick", PX(u), Y0, PX(u), Y0 + 4), tx("num", PX(u), Y0 + 16, t.num(u, u === 0.5 ? 1 : 0)));
      });
      [0, 1, 2, 3].forEach(function (d) {
        out.push(ln("tick", X0 - 4, PY(d), X0, PY(d)), tx("num", X0 - 7, PY(d) + 3.5, t.num(d, 0), "end"));
      });
      out.push(tx("num", X1 - 14, Y0 + 34, it("x") + "/" + it("L"), "start"));
      out.push(tx("num", X0 + 6, YT - 6, it("L") + "|" + it("ψ") + "|" + sup("2"), "start"));
      // the average over a period, in grey, then the density at t
      out.push(curve("muted", 0, 1));
      out.push(curve("path", Math.cos(2 * Math.PI * v.t), 1));
      out.push(dot("dot-a", PX(m.mean), Y0));
      out.push(tx("lab a", x0, 70, it("t") + " = " + t.num(v.t, 2) + " " + it("T"), "start"));
      out.push(tx("lab a", x0, 95, "⟨" + it("x") + "⟩ = " + t.num(m.mean, 3) + " " + it("L"), "start"));
      return out.join("");
    },
  };
})());
